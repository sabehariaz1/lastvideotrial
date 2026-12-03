"""Step 1: generate calm AI narration (Kokoro) for every segment + durations.json"""
import re, json, os
import numpy as np, soundfile as sf
from kokoro import KPipeline
from script_data import SEGMENTS

SR, VOICE = 24000, "af_nicole"     # try "af_heart", "bf_emma" (British, lang_code="b"), or "af_nicole"
BASE, SLOW, PAUSE = 0.94, 0.82, 0.50
os.makedirs("media/audio", exist_ok=True)
pipe = KPipeline(lang_code="a")     # use "b" for British voices like bf_emma

def speak(text, speed):
    parts = [a.numpy() if hasattr(a, "numpy") else np.asarray(a)
             for _, _, a in pipe(text, voice=VOICE, speed=speed, split_pattern=r"\n+")]
    return np.concatenate(parts) if parts else np.zeros(0, dtype=np.float32)

sil = lambda s: np.zeros(int(SR * s), dtype=np.float32)
durs = {}
for key, text in SEGMENTS:
    out, slow = [sil(0.4)], False
    for tok in re.split(r"(\[pause\]|\[slow down\])", text):
        tok = tok.strip()
        if not tok: continue
        if tok == "[pause]": out.append(sil(PAUSE))
        elif tok == "[slow down]": slow = True
        else:
            out.append(speak(tok, SLOW if slow else BASE)); slow = False
    out.append(sil(0.4))
    audio = np.concatenate(out)
    sf.write(f"media/audio/{key}.wav", audio, SR)
    durs[key] = len(audio) / SR
    print(key, round(durs[key], 1), "s")
json.dump(durs, open("media/audio/durations.json", "w"))
print("total", round(sum(durs.values())/60, 1), "min")
