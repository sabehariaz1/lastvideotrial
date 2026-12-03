"""Step 2: render with  manim -qh scene.py CoachingVideo
Anti-overlap rules: every segment fades out the previous visuals before new ones appear
(unless it deliberately builds on them in a fixed, pre-planned slot); content lives
inside x∈[-6.5,6.5], y∈[-3.1,2.7]; heading sits above y=2.7; watermark sits alone in the
bottom-right corner below the content zone."""
import json
from manim import *
from script_data import SEGMENTS

DUR = json.load(open("media/audio/durations.json"))
INK, PAPER, ACCENT, BLUE = "#3B2F2F", "#FBF4E6", "#C0562B", "#2F6690"
FONT = ""   # e.g. "Comic Neue" or "Patrick Hand" for a handwritten feel (must be installed)

def T(s, size=34, color=INK, **kw):
    if FONT: kw["font"] = FONT
    t = Text(s, font_size=size, color=color, **kw)
    if t.width > 12: t.scale_to_fit_width(12)
    return t

class CoachingVideo(Scene):
    # ---------- helpers ----------
    def put(self, m, anim=FadeIn, rt=1.0):
        self.live.append(m); self.play(anim(m), run_time=rt)
    def wipe(self):
        if self.live:
            self.play(*[FadeOut(m) for m in self.live], run_time=0.8)
            self.remove(*self.live); self.live = []
    def head(self, s): return T(s, 40, ACCENT).to_edge(UP, buff=0.5)
    def notebook(self, w=6.5, h=3.4):
        return Rectangle(width=w, height=h, color=INK, stroke_width=4, fill_color=WHITE, fill_opacity=1)
    def dots(self, a, b, cx, cy, color=INK):
        return VGroup(*[Dot(radius=0.11, color=color).move_to([cx-0.75+0.5*(i%4), cy+0.7-0.5*(i//4), 0])
                        for i in range(a, b)])
    def rooms(self):
        L = Square(3, color=INK, stroke_width=4).move_to(LEFT*2.2+UP*0.2)
        R = Square(3, color=INK, stroke_width=4).move_to(RIGHT*2.2+UP*0.2)
        a1 = Arrow(LEFT*0.5, RIGHT*0.5, buff=0, color=BLUE).move_to(UP*0.5)
        a2 = Arrow(RIGHT*0.5, LEFT*0.5, buff=0, color=BLUE).move_to(DOWN*0.1)
        return VGroup(L, R, a1, a2)

    # ---------- segment runner ----------
    def construct(self):
        self.camera.background_color = PAPER
        wm = Text("coachingg101", font_size=22, color=INK).set_opacity(0.35)
        wm.to_corner(DR, buff=0.25).set_z_index(100)
        self.add(wm)                                  # permanent watermark
        self.live = []
        self.wait(1.2)
        for key, _ in SEGMENTS:
            self.add_sound(f"media/audio/{key}.wav")
            t0 = self.renderer.time
            getattr(self, "v_" + key)()
            self.wait(max(0.3, DUR[key] - (self.renderer.time - t0)))
        self.wait(1.5); self.wipe(); self.wait(1.0)

    # ---------- visuals ----------
    def v_intro1(self):
        cup = VGroup(RoundedRectangle(width=0.9, height=0.8, corner_radius=0.15, color=INK, fill_color="#E9D8B4", fill_opacity=1),
                     Arc(radius=0.3, start_angle=-PI/2, angle=PI, color=INK).shift(RIGHT*0.45))
        pencil = Line(LEFT, RIGHT, color="#E0B030", stroke_width=10)
        desk = VGroup(cup, self.notebook(4.4, 2.8), pencil).arrange(RIGHT, buff=0.9).move_to(DOWN*0.2)
        self.put(self.head("Equilibrium, slowly")); self.put(desk)
    def v_intro2(self):
        self.wipe()
        nb = self.notebook(); word = T("equilibrium.", 56).move_to(nb)
        cap = T("pictures first, chemistry second", 30, BLUE).move_to(DOWN*2.3)
        self.put(self.head("No rush")); self.put(nb); self.put(word, Write, 1.5); self.put(cap)
    def v_rooms(self):
        self.wipe()
        r = self.rooms()
        self.put(self.head("Two rooms, one open door")); self.put(r)
        self.put(self.dots(0, 6, -2.2, 0.2)); self.put(self.dots(0, 6, 2.2, 0.2))
    def v_rooms2(self):
        self.put(T("steady, but not still", 44, ACCENT).move_to(DOWN*2.2), Write, 1.5)
    def v_defn(self):
        self.wipe()
        eq = T("A  ⇌  B", 84)
        g = VGroup(eq, T("forward rate = reverse rate", 46, ACCENT), T("equal rates ≠ equal amounts", 32, BLUE)
                   ).arrange(DOWN, buff=0.6).move_to(DOWN*0.2)
        self.put(self.head("Reversible reactions"))
        for m in g: self.put(m, Write, 1.2)
    def v_disturb(self):
        self.wipe()
        self.put(self.head("Disturb it...")); self.put(self.rooms())
        self.put(self.dots(0, 5, -2.2, 0.2)); self.put(self.dots(0, 5, 2.2, 0.2))
        self.put(self.dots(5, 9, -2.2, 0.2, ACCENT))
        self.put(T("it shifts to oppose the change", 38, ACCENT).move_to(DOWN*2.2), Write, 1.5)
    def rows(self, title, lines, size=34, colors=None):
        self.wipe(); self.put(self.head(title))
        g = VGroup(*[T(s, size, (colors or {}).get(i, INK)) for i, s in enumerate(lines)]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(DOWN*0.4)
        if g.width > 12: g.scale_to_fit_width(12)
        for m in g: self.put(m, Write, 1.0)
    def v_conc(self):
        self.rows("1. Concentration", ["add reactant  →  shifts right (more product)",
            "remove product  →  shifts right", "add product / remove reactant  →  shifts left",
            "the system pushes against what you changed"], colors={3: ACCENT})
    def v_pressure(self):
        self.wipe(); self.put(self.head("2. Pressure (gases only)"))
        cyl = Rectangle(width=2.4, height=2.4, color=INK, stroke_width=4)
        plate = Line(LEFT*1.2, RIGHT*1.2, color=ACCENT, stroke_width=8).move_to(cyl.get_top()+DOWN*0.3)
        gas = VGroup(*[Dot(radius=0.09, color=BLUE).move_to(cyl.get_center()+[(i%3-1)*0.6, -0.1-(i//3)*0.5, 0]) for i in range(9)])
        txt = VGroup(T("↑ pressure  →  side with fewer gas particles", 30),
                     T("↓ pressure  →  side with more gas particles", 30),
                     T("equal gas particles  →  no shift", 30),
                     T("count gases only (not solids / liquids)", 30, ACCENT)).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        g = VGroup(VGroup(cyl, plate, gas), txt).arrange(RIGHT, buff=0.8).move_to(DOWN*0.4)
        if g.width > 12: g.scale_to_fit_width(12)
        self.put(g); self.play(plate.animate.shift(DOWN*0.5), run_time=1.5)
    def v_temp(self):
        self.rows("3. Temperature", ["exothermic: heat is a product", "endothermic: heat is a reactant",
            "↑ temperature  →  shifts endothermic way", "↓ temperature  →  shifts exothermic way",
            "only temperature changes K"], size=32, colors={4: ACCENT})
    # Haber process
    def v_haber1(self):
        self.wipe(); self.put(self.head("The Haber process"))
        self.eq = T("N₂(g) + 3H₂(g)  ⇌  2NH₃(g)", 46)
        self.dh = T("ΔH = –92 kJ/mol  (exothermic)", 32, BLUE)
        self.gas = T("4 gas molecules  →  2 gas molecules", 32, BLUE)
        VGroup(self.eq, self.dh, self.gas).arrange(DOWN, buff=0.45).move_to(DOWN*0.2)
        for m in (self.eq, self.dh, self.gas): self.put(m, Write, 1.2)
    def haber_row(self, y, s, color=INK):
        self.put(T(s, 32, color).move_to(UP*y), Write, 1.2)
    def v_haber2(self):
        self.play(FadeOut(self.dh), FadeOut(self.gas), run_time=0.8)
        self.live = [m for m in self.live if m not in (self.dh, self.gas)]; self.remove(self.dh, self.gas)
        self.play(self.eq.animate.scale(0.8).move_to(UP*1.8), run_time=1)
        self.haber_row(0.7, "+ N₂   →   shifts right:  more NH₃")
    def v_haber3(self): self.haber_row(-0.3, "↑ pressure   →   shifts right:  4 gas → 2 gas")
    def v_haber4(self):
        self.haber_row(-1.3, "↑ temperature   →   shifts left:  less NH₃", ACCENT)
        self.haber_row(-2.5, "industry balances yield and speed", BLUE)
    # slips
    def v_slips0(self):
        self.wipe(); self.put(self.head("Common slips"))
    def slip(self, y, s, color=INK, size=36): self.put(T(s, size, color).move_to(UP*y), Write, 1.3)
    def v_slip1(self): self.slip(1.2, "Equal rates ≠ equal amounts")
    def v_slip2(self): self.slip(-0.2, "Temperature changes K. Concentration and pressure don't.", ACCENT, 30)
    def v_slip3(self): self.slip(-1.6, "Catalyst: faster, not further", BLUE)
    # close
    def v_close1(self):
        self.wipe()
        self.rows("In short", ["steady, but not still: forward rate = reverse rate", "disturb it  →  it shifts to oppose the change",
            "concentration:  use it up or replace it", "pressure:  fewer gas molecules",
            "temperature:  heat is a reactant or a product"], size=32)
    def v_close2(self):
        self.wipe()
        a = T("One calm question beats ten rushed ones.", 40, ACCENT)
        b = T("Say the three rules out loud, then work it through slowly.", 30)
        c = T("coachingg101", 30, BLUE)
        VGroup(a, b, c).arrange(DOWN, buff=0.6).move_to(UP*0.2)
        self.put(a, Write, 1.5); self.put(b, Write, 1.5); self.put(c)
