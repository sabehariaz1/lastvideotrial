"""
scene.py  --  coachingg101 | Equilibrium: Kc, Kp, Factors, Gibbs & Entropy

Render everything:        manim -qh scene.py CoachingVideo
Render ONE bite (1-7):    BITE=3 manim -qh scene.py CoachingVideo

Timing: every beat() waits until the matching narration clip has finished,
using DUR[segment_id] from media/audio/durations.json  ({"b1_hook": 12.4, ...}).
If the file / key is missing, a words-per-second estimate is used so you can preview.

Audio: narrate.py is assumed to produce media/audio/<id>.mp3 and the JSON above.
Set ATTACH_AUDIO = True only if you want Manim itself to mux the clips in.

Safe zone: content x in [-6.5, 6.5], y in [-3.1, 2.7]; headings sit above y = 2.7;
"coachingg101" watermark is fixed bottom-right.
"""
import json
import os
from contextlib import contextmanager

from manim import *

from script_data import SEGMENTS

# ----------------------------------------------------------------- config
ATTACH_AUDIO = False
AUDIO_DIR = os.path.join("media", "audio")
GAP = 0.25  # breathing room after each narration clip

XMIN, XMAX, YMIN, YMAX = -6.5, 6.5, -3.1, 2.7

BG = "#0B1020"
CYAN = "#4CC9F0"
PINK = "#F72585"
YELLOW = "#FFD60A"
GREEN = "#80ED99"
ORANGE = "#FF9F1C"
RED = "#FF4D6D"
SOFT = "#C9D1E8"


def _load_dur():
    d = {}
    p = os.path.join(AUDIO_DIR, "durations.json")
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            d = json.load(f)
    for s in SEGMENTS:  # fallback estimate (~2.5 words / second)
        if s["id"] not in d:
            d[s["id"]] = max(3.0, len(s["text"].split()) / 2.5)
    return d


DUR = _load_dur()


# ----------------------------------------------------------------- helpers
def fit(m):
    """Scale down if too big, then nudge inside the safe zone."""
    s = min(1.0,
            (XMAX - XMIN) / max(m.width, 1e-6),
            (YMAX - YMIN) / max(m.height, 1e-6))
    if s < 1.0:
        m.scale(s)
    dx = dy = 0.0
    if m.get_left()[0] < XMIN:
        dx = XMIN - m.get_left()[0]
    elif m.get_right()[0] > XMAX:
        dx = XMAX - m.get_right()[0]
    if m.get_top()[1] > YMAX:
        dy = YMAX - m.get_top()[1]
    elif m.get_bottom()[1] < YMIN:
        dy = YMIN - m.get_bottom()[1]
    return m.shift(RIGHT * dx + UP * dy)


def frac(num_tex, den_tex, scale=1.0):
    n = MathTex(num_tex).scale(scale)
    d = MathTex(den_tex).scale(scale)
    w = max(n.width, d.width) + 0.3
    bar = Line(LEFT * w / 2, RIGHT * w / 2, stroke_width=3, color=WHITE)
    g = VGroup(n, bar, d).arrange(DOWN, buff=0.15)
    return g, n, bar, d


def kexpr(lhs, num_tex, den_tex, scale=1.0, num_col=GREEN, den_col=ORANGE):
    """K = numerator / denominator, with handy sub-parts (.lhs .num .bar .den)."""
    L = MathTex(lhs + "=", color=CYAN).scale(scale)
    F, n, bar, d = frac(num_tex, den_tex, scale)
    n.set_color(num_col)
    d.set_color(den_col)
    g = VGroup(L, F).arrange(RIGHT, buff=0.25)
    g.lhs, g.num, g.bar, g.den = L, n, bar, d
    return g


def txt(s, size=28, color=WHITE, **kw):
    return Text(s, font_size=size, color=color, **kw)


def pill(mob, color, buff=0.25):
    return SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.15, stroke_width=3)


# ----------------------------------------------------------------- scene
class CoachingVideo(Scene):
    # ---------- infrastructure
    def construct(self):
        self.camera.background_color = BG
        self.wm = Text("coachingg101", font_size=20, color=GREY_B).set_opacity(0.85)
        self.wm.move_to([5.55, -3.55, 0])
        self.add(self.wm)
        self._head = None
        self._sid = None
        self._t0 = 0.0

        bites = [self.bite1, self.bite2, self.bite3, self.bite4,
                 self.bite5, self.bite6, self.bite7]
        only = os.environ.get("BITE")
        for i, b in enumerate(bites, 1):
            if only and str(i) != only:
                continue
            b()
        self.wipe(keep_head=False)
        self.wait(0.5)

    @contextmanager
    def beat(self, sid):
        self._sid, self._t0 = sid, self.time
        if ATTACH_AUDIO:
            p = os.path.join(AUDIO_DIR, f"{sid}.mp3")
            if os.path.exists(p):
                self.add_sound(p)
        yield
        rem = DUR[sid] + GAP - (self.time - self._t0)
        if rem > 0:
            self.wait(rem)

    def wait_to(self, fraction):
        """Wait until `fraction` of the current narration clip has elapsed."""
        target = self._t0 + fraction * DUR[self._sid]
        if target > self.time:
            self.wait(target - self.time)

    def wipe(self, keep_head=True):
        keep = {id(self.wm)}
        if keep_head and self._head is not None:
            keep.add(id(self._head))
        others = [m for m in self.mobjects if id(m) not in keep]
        if others:
            self.play(*[FadeOut(m) for m in others], run_time=0.4)

    def new_bite(self, n, title):
        self.wipe(keep_head=False)
        head = Text(f"Bite {n}  |  {title}", font_size=34, weight=BOLD, color=YELLOW)
        if head.width > 12:
            head.scale(12 / head.width)
        head.move_to([0, 3.3, 0])  # strictly above y = 2.7
        self._head = head
        self.play(Write(head), run_time=0.8)

    def tag(self, s):
        t = txt(s, 24, BG, weight=BOLD)
        box = RoundedRectangle(corner_radius=0.2, width=t.width + 0.6, height=t.height + 0.3,
                               fill_color=YELLOW, fill_opacity=1, stroke_width=0)
        g = VGroup(box, t).move_to([0, 2.25, 0])
        self.play(FadeIn(g, shift=DOWN * 0.2), run_time=0.4)
        return g

    def think(self, secs=2.5):
        """Pause-and-predict countdown ring (top-right, clear of content)."""
        ring = Circle(radius=0.35, color=YELLOW, stroke_width=6).move_to([5.9, 2.2, 0])
        q = txt("?", 30, YELLOW).move_to(ring)
        self.play(FadeIn(ring), FadeIn(q), run_time=0.3)
        self.play(Uncreate(ring), run_time=secs, rate_func=linear)
        self.play(FadeOut(q), run_time=0.2)

    def caption(self, s, y=-2.4, color=YELLOW, size=28):
        c = txt(s, size, color).move_to([0, y, 0])
        return fit(c)

    # =================================================================
    # BITE 1  --  Kc expression
    # =================================================================
    def bite1(self):
        self.new_bite(1, "The Kc Expression")

        with self.beat("b1_hook"):
            cards = []
            for expr, col, lab in (
                (kexpr("K_c", "[NH_3]", "[N_2][H_2]", 0.85), RED, "0 marks"),
                (kexpr("K_c", "[NH_3]^{2}", "[N_2][H_2]^{3}", 0.85), GREEN, "Full marks"),
            ):
                box = pill(expr, col, 0.3)
                t = txt(lab, 28, col).next_to(box, DOWN, buff=0.25)
                cards.append(VGroup(expr, box, t))
            row = VGroup(*cards).arrange(RIGHT, buff=1.0).move_to([0, 0.2, 0])
            fit(row)
            sub = self.caption("Same reaction. Same effort. Different powers.", -2.3, WHITE)
            self.play(FadeIn(cards[0], shift=UP * 0.3))
            self.wait_to(0.35)
            self.play(FadeIn(cards[1], shift=UP * 0.3))
            self.wait_to(0.6)
            self.play(Write(sub))

        self.wipe()
        with self.beat("b1_rule"):
            rxn = MathTex(r"aA+bB\rightleftharpoons cC+dD").scale(1.1).move_to([0, 1.8, 0])
            expr = kexpr("K_c", r"[C]^{c}[D]^{d}", r"[A]^{a}[B]^{b}", 1.1).move_to([0, -0.1, 0])
            cap1 = self.caption("[ ]  =  concentration in mol/dm³", -1.8, SOFT, 26)
            cap2 = self.caption("Power = the coefficient in the balanced equation", -2.5, YELLOW, 28)
            self.play(Write(rxn))
            self.play(FadeIn(expr.lhs), Create(expr.bar))
            self.play(FadeIn(expr.num, shift=DOWN * 0.2))
            self.play(FadeIn(expr.den, shift=UP * 0.2))
            self.play(FadeIn(cap1))
            self.wait_to(0.7)
            self.play(Indicate(expr.num), Indicate(expr.den), FadeIn(cap2))

        self.wipe()
        with self.beat("b1_check"):
            t = self.tag("PAUSE & PREDICT: write Kc")
            hab = MathTex(r"N_2+3H_2\rightleftharpoons 2NH_3").scale(1.2).move_to([0, 1.2, 0])
            self.play(Write(hab))
            self.think(2.5)
            self.wait_to(0.4)
            ans = kexpr("K_c", r"[NH_3]^{2}", r"[N_2]\,[H_2]^{3}", 1.2).move_to([0, -0.5, 0])
            cap = self.caption("2 becomes a power on NH3  |  3 becomes a cube on H2", -2.4, YELLOW, 26)
            self.play(FadeIn(ans, shift=UP * 0.3))
            self.play(Indicate(ans.num), Indicate(ans.den), FadeIn(cap))

    # =================================================================
    # BITE 2  --  Units of Kc
    # =================================================================
    def bite2(self):
        self.new_bite(2, "Units of Kc")

        with self.beat("b2_hook"):
            a = txt("Don't memorise units.", 44, WHITE)
            b = txt("Derive them.", 54, GREEN, weight=BOLD)
            g = VGroup(a, b).arrange(DOWN, buff=0.4).move_to([0, 0, 0])
            fit(g)
            self.play(Write(a))
            self.wait_to(0.6)
            self.play(FadeIn(b, scale=1.2))

        self.wipe()
        with self.beat("b2_derive"):
            k = kexpr("K_c", r"[NH_3]^{2}", r"[N_2]\,[H_2]^{3}", 0.9).move_to([0, 1.6, 0])
            sub = MathTex(
                r"\frac{(\text{mol dm}^{-3})^{2}}"
                r"{(\text{mol dm}^{-3})(\text{mol dm}^{-3})^{3}}"
            ).scale(0.85).move_to([0, 0.2, 0])
            simp = MathTex(
                r"=\frac{\text{mol}^{2}\,\text{dm}^{-6}}{\text{mol}^{4}\,\text{dm}^{-12}}"
            ).scale(0.9).move_to([0, -1.1, 0])
            res = MathTex(r"K_c:\ \text{mol}^{-2}\,\text{dm}^{6}", color=GREEN).scale(1.2)
            res.move_to([0, -2.4, 0])
            box = pill(res, GREEN, 0.2)
            self.play(FadeIn(k))
            self.wait_to(0.2)
            self.play(Write(sub))
            self.wait_to(0.5)
            self.play(Write(simp))
            self.wait_to(0.75)
            self.play(Write(res), Create(box))

        self.wipe()
        with self.beat("b2_check"):
            self.tag("PAUSE & PREDICT: units?")
            rxn = MathTex(r"H_2+I_2\rightleftharpoons 2HI").scale(1.2).move_to([0, 1.2, 0])
            k = kexpr("K_c", r"[HI]^{2}", r"[H_2][I_2]", 1.1).move_to([0, -0.4, 0])
            self.play(Write(rxn))
            self.play(FadeIn(k))
            self.think(2.5)
            self.wait_to(0.45)
            ans = txt("No units  (powers on top = powers on bottom)", 30, GREEN, weight=BOLD)
            ans.move_to([0, -1.9, 0])
            fit(ans)
            self.play(Write(ans), Indicate(k.num), Indicate(k.den))

    # =================================================================
    # BITE 3  --  Heterogeneous Kc
    # =================================================================
    def bite3(self):
        self.new_bite(3, "Heterogeneous Kc")

        with self.beat("b3_hook"):
            solids = VGroup(*[
                Square(0.6, fill_color=GREY_B, fill_opacity=0.9, stroke_width=0) for _ in range(4)
            ]).arrange(RIGHT, buff=0.25)
            s_lab = txt("solids, pure liquids: sit in the corner (left out)", 24, GREY_B)
            movers = VGroup(*[
                Dot(radius=0.2, color=c)
                for c in (CYAN, PINK, YELLOW, GREEN)
            ]).arrange(RIGHT, buff=0.5)
            m_lab = txt("gases, aqueous: moving about (counted)", 24, GREEN)
            left = VGroup(solids, s_lab).arrange(DOWN, buff=0.35)
            right = VGroup(movers, m_lab).arrange(DOWN, buff=0.35)
            both = VGroup(left, right).arrange(DOWN, buff=1.0).move_to([0, -0.1, 0])
            fit(both)
            self.play(FadeIn(left))
            self.wait_to(0.45)
            self.play(FadeIn(right))
            self.play(*[Indicate(d) for d in movers])

        self.wipe()
        with self.beat("b3_rule"):
            h1 = txt("Homogeneous", 32, CYAN, weight=BOLD)
            h1s = txt("all one phase", 26, SOFT)
            h2 = txt("Heterogeneous", 32, PINK, weight=BOLD)
            h2s = txt("mixed phases", 26, SOFT)
            c1 = VGroup(h1, h1s).arrange(DOWN, buff=0.2)
            c2 = VGroup(h2, h2s).arrange(DOWN, buff=0.2)
            cols = VGroup(c1, c2).arrange(RIGHT, buff=2.5).move_to([0, 1.2, 0])
            rule = txt("Solids and pure liquids are NOT in the Kc expression", 30, YELLOW, weight=BOLD)
            rule.move_to([0, -0.9, 0])
            fit(rule)
            why = self.caption("Their concentration stays (essentially) constant", -1.9, SOFT, 26)
            self.play(FadeIn(c1))
            self.play(FadeIn(c2))
            self.wait_to(0.45)
            self.play(Write(rule))
            self.play(FadeIn(why))

        self.wipe()
        with self.beat("b3_check"):
            self.tag("SPOT THE DISAPPEARING SPECIES")
            r = MathTex(r"CaCO_3(s)", r"\rightleftharpoons", r"CaO(s)", r"+", r"CO_2(g)").scale(1.1)
            r.move_to([0, 1.1, 0])
            fit(r)
            self.play(Write(r))
            self.think(2.5)
            self.wait_to(0.4)
            x1, x2 = Cross(r[0], stroke_color=RED), Cross(r[2], stroke_color=RED)
            k = MathTex(r"K_c=[CO_2]", color=CYAN).scale(1.3).move_to([0, -0.7, 0])
            u = MathTex(r"\text{units: mol dm}^{-3}", color=GREEN).scale(0.95).move_to([0, -1.8, 0])
            self.play(Create(x1), Create(x2))
            self.play(Write(k))
            self.play(FadeIn(u))

    # =================================================================
    # BITE 4  --  Partial pressure
    # =================================================================
    def _pbar(self):
        data = [(0.51, "N_2", CYAN), (0.28, "H_2", YELLOW), (0.52, "NH_3", PINK)]
        tot, W = 1.31, 10.0
        parts = []
        for n, lab, c in data:
            rect = Rectangle(width=W * n / tot, height=1.0, fill_color=c, fill_opacity=0.9,
                             stroke_color=WHITE, stroke_width=2)
            label = MathTex(lab, color=BG).scale(0.9).move_to(rect)
            parts.append(VGroup(rect, label))
        return VGroup(*parts).arrange(RIGHT, buff=0)

    def bite4(self):
        self.new_bite(4, "Partial Pressure")

        with self.beat("b4_hook"):
            bar = self._pbar().move_to([0, 0.9, 0])
            brace = Brace(bar, DOWN, color=WHITE)
            tp = txt("total pressure", 26, WHITE).next_to(brace, DOWN, buff=0.15)
            cap = self.caption("Each gas gets a slice = its partial pressure", -1.9, YELLOW, 28)
            for p in bar:
                self.play(FadeIn(p, shift=UP * 0.2), run_time=0.5)
            self.wait_to(0.5)
            self.play(GrowFromCenter(brace), FadeIn(tp))
            self.play(FadeIn(cap))

        self.wipe()
        with self.beat("b4_rule"):
            f1 = MathTex(r"x_A=\frac{n_A}{n_{total}}", color=CYAN).scale(1.2).move_to([0, 1.5, 0])
            f2 = MathTex(r"p_A=x_A\times P_{total}", color=GREEN).scale(1.2).move_to([0, 0.0, 0])
            f3 = MathTex(r"p_A+p_B+p_C=P_{total}", color=YELLOW).scale(1.0).move_to([0, -1.4, 0])
            l1 = txt("mole fraction", 24, SOFT).next_to(f1, RIGHT, buff=0.6)
            l2 = txt("partial pressure", 24, SOFT).next_to(f2, RIGHT, buff=0.6)
            l3 = txt("self-check!", 24, SOFT).next_to(f3, RIGHT, buff=0.6)
            self.play(Write(f1), FadeIn(l1))
            self.wait_to(0.35)
            self.play(Write(f2), FadeIn(l2))
            self.wait_to(0.7)
            self.play(Write(f3), FadeIn(l3))

        self.wipe()
        with self.beat("b4_work"):
            given = VGroup(
                MathTex(r"n_{N_2}=0.51", color=CYAN),
                MathTex(r"n_{H_2}=0.28", color=YELLOW),
                MathTex(r"n_{NH_3}=0.52", color=PINK),
                MathTex(r"P_{total}=2.35\ \text{atm}", color=WHITE),
            ).scale(0.8).arrange(RIGHT, buff=0.5).move_to([0, 1.9, 0])
            fit(given)
            q = txt("Find p(H2)", 28, YELLOW, weight=BOLD).move_to([0, 1.1, 0])
            s1 = MathTex(r"n_{total}=0.51+0.28+0.52=1.31\ \text{mol}").scale(0.9)
            s2 = MathTex(r"x_{H_2}=\frac{0.28}{1.31}\approx 0.214").scale(0.9)
            s3 = MathTex(r"p_{H_2}=0.214\times 2.35\approx 0.50\ \text{atm}", color=GREEN).scale(0.95)
            steps = VGroup(s1, s2, s3).arrange(DOWN, buff=0.4).move_to([0, -0.7, 0])
            fit(steps)
            self.play(FadeIn(given))
            self.play(Write(q))
            self.think(2.0)
            self.wait_to(0.4)
            self.play(Write(s1))
            self.wait_to(0.6)
            self.play(Write(s2))
            self.wait_to(0.8)
            self.play(Write(s3), Create(pill(s3, GREEN, 0.15)))

    # =================================================================
    # BITE 5  --  Kp expression
    # =================================================================
    def bite5(self):
        self.new_bite(5, "The Kp Expression")

        with self.beat("b5_hook"):
            kc = VGroup(MathTex("K_c", color=CYAN).scale(1.6), txt("concentration, [ ]", 26, SOFT))
            kp = VGroup(MathTex("K_p", color=PINK).scale(1.6), txt("partial pressure, p", 26, SOFT))
            kc.arrange(DOWN, buff=0.3)
            kp.arrange(DOWN, buff=0.3)
            row = VGroup(kc, kp).arrange(RIGHT, buff=2.5).move_to([0, 0, 0])
            arrow = Arrow(kc.get_right(), kp.get_left(), buff=0.3, color=YELLOW)
            self.play(FadeIn(kc))
            self.wait_to(0.4)
            self.play(GrowArrow(arrow))
            self.play(FadeIn(kp))

        self.wipe()
        with self.beat("b5_rule"):
            k = kexpr("K_p", r"p_{NH_3}^{2}", r"p_{N_2}\,p_{H_2}^{3}", 1.1).move_to([0, 1.3, 0])
            u = MathTex(
                r"\frac{\text{kPa}^{2}}{\text{kPa}\cdot\text{kPa}^{3}}=\text{kPa}^{-2}"
            ).scale(1.0).move_to([0, -0.7, 0])
            cap = self.caption("Same layout as Kc: swap [ ] for p", -2.2, YELLOW, 28)
            self.play(FadeIn(k, shift=UP * 0.2))
            self.play(FadeIn(cap))
            self.wait_to(0.55)
            self.play(Write(u), Create(pill(u, GREEN, 0.2)))

        self.wipe()
        with self.beat("b5_check"):
            self.tag("PAUSE & PREDICT: units of Kp?")
            rxn = MathTex(r"2SO_2+O_2\rightleftharpoons 2SO_3").scale(1.0).move_to([0, 1.5, 0])
            k = kexpr("K_p", r"p_{SO_3}^{2}", r"p_{SO_2}^{2}\,p_{O_2}", 0.9).move_to([0, 0.1, 0])
            self.play(Write(rxn))
            self.play(FadeIn(k))
            self.think(2.5)
            self.wait_to(0.35)
            ans = MathTex(r"\text{units: kPa}^{-1}", color=GREEN).scale(1.0).move_to([0, -1.0, 0])
            self.play(Write(ans))
            self.wait_to(0.6)
            het = MathTex(r"CaCO_3(s)\rightleftharpoons CaO(s)+CO_2(g):\quad K_p=p_{CO_2}", color=CYAN)
            het.scale(0.85).move_to([0, -2.2, 0])
            fit(het)
            self.play(Write(het))

    # =================================================================
    # BITE 6  --  What changes K?
    # =================================================================
    def bite6(self):
        self.new_bite(6, "What Changes K?")

        with self.beat("b6_hook"):
            self.tag("PAUSE & PREDICT")
            q = txt("Squeeze the container.\nDoes K change?", 40, WHITE, line_spacing=0.8)
            q.move_to([0, 0.4, 0])
            fit(q)
            self.play(Write(q))
            self.think(2.0)
            self.wait_to(0.6)
            no = txt("NO", 64, RED, weight=BOLD).move_to([0, -1.9, 0])
            self.play(FadeIn(no, scale=1.4))

        self.wipe()
        with self.beat("b6_conc_pressure"):
            hdr = [txt("Change", 24, SOFT, weight=BOLD), txt("Position", 24, SOFT, weight=BOLD),
                   txt("K", 24, SOFT, weight=BOLD)]
            rows = [
                (txt("Concentration", 26, CYAN), txt("shifts", 26, WHITE), txt("unchanged", 26, GREEN)),
                (txt("Pressure", 26, ORANGE), txt("shifts", 26, WHITE), txt("unchanged", 26, GREEN)),
                (txt("Catalyst", 26, PINK), txt("no change", 26, WHITE), txt("unchanged", 26, GREEN)),
            ]
            cells = hdr + [c for r in rows for c in r]
            grid = VGroup(*cells).arrange_in_grid(rows=4, cols=3, buff=(1.0, 0.5),
                                                  col_alignments="lll").move_to([0, 0.3, 0])
            fit(grid)
            cap = self.caption("A catalyst gets you there faster, not further.", -2.4, YELLOW, 26)
            self.play(FadeIn(VGroup(*cells[:3])))
            for i in range(1, 4):
                self.play(FadeIn(VGroup(*cells[i * 3:(i + 1) * 3]), shift=UP * 0.15), run_time=0.6)
                self.wait_to(0.2 + 0.2 * i)
            self.play(FadeIn(cap))

        self.wipe()
        with self.beat("b6_temp"):
            def row(label, col, ans, anscol):
                return VGroup(
                    txt(label, 26, col, weight=BOLD),
                    MathTex(r"T\uparrow\ \Rightarrow", color=WHITE).scale(0.9),
                    txt(ans, 26, anscol, weight=BOLD),
                ).arrange(RIGHT, buff=0.4)
            r1 = row("Exothermic (forward)", CYAN, "shifts back: K goes DOWN", RED)
            r2 = row("Endothermic (forward)", ORANGE, "shifts forward: K goes UP", GREEN)
            rows = VGroup(r1, r2).arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to([0, 1.0, 0])
            fit(rows)
            key = txt("ONLY temperature changes K", 36, YELLOW, weight=BOLD).move_to([0, -1.6, 0])
            fit(key)
            kbox = pill(key, YELLOW, 0.25)
            self.play(FadeIn(r1, shift=RIGHT * 0.3))
            self.wait_to(0.3)
            self.play(FadeIn(r2, shift=RIGHT * 0.3))
            self.wait_to(0.6)
            self.play(Circumscribe(r1, color=RED))
            self.wait_to(0.85)
            self.play(Write(key), Create(kbox))

    # =================================================================
    # BITE 7  --  Gibbs, entropy and K
    # =================================================================
    def bite7(self):
        self.new_bite(7, "Gibbs, Entropy and K")

        with self.beat("b7_hook"):
            q = txt("Will it actually happen?", 46, WHITE).move_to([0, 0.8, 0])
            fit(q)
            v = MathTex(r"\Delta G\le 0\ \Rightarrow\ \text{feasible}", color=GREEN).scale(1.3)
            v.move_to([0, -0.8, 0])
            self.play(Write(q))
            self.wait_to(0.5)
            self.play(Write(v))

        self.wipe()
        with self.beat("b7_eq"):
            eq = MathTex(r"\Delta G=-RT\ln K", color=CYAN).scale(1.7).move_to([0, 1.4, 0])
            n1 = MathTex(r"R=8.31\ \text{J K}^{-1}\text{mol}^{-1}").scale(0.9)
            n2 = txt("T in kelvin", 26, SOFT)
            n3 = txt("answer in J/mol: divide by 1000 for kJ/mol", 26, SOFT)
            notes = VGroup(n1, n2, n3).arrange(DOWN, buff=0.25).move_to([0, -0.5, 0])
            big = txt("Large K  =>  negative delta G  =>  feasible", 28, GREEN, weight=BOLD)
            big.move_to([0, -2.4, 0])
            fit(big)
            self.play(Write(eq))
            self.wait_to(0.3)
            self.play(FadeIn(notes, shift=UP * 0.2))
            self.wait_to(0.75)
            self.play(Write(big))

        self.wipe()
        with self.beat("b7_entropy"):
            labels = [txt("Surroundings", 26, ORANGE), txt("Total", 26, GREEN), txt("Link to G", 26, CYAN)]
            eqs = [
                MathTex(r"\Delta S_{surr}=-\frac{\Delta H}{T}", color=ORANGE).scale(1.0),
                MathTex(r"\Delta S_{total}=R\ln K", color=GREEN).scale(1.0),
                MathTex(r"\Delta G=-T\,\Delta S_{total}", color=CYAN).scale(1.0),
            ]
            cells = [m for pair in zip(labels, eqs) for m in pair]
            grid = VGroup(*cells).arrange_in_grid(rows=3, cols=2, buff=(1.0, 0.7),
                                                  col_alignments="lr").move_to([0, 0.1, 0])
            fit(grid)
            for i in range(3):
                self.play(FadeIn(VGroup(cells[2 * i], cells[2 * i + 1]), shift=UP * 0.2), run_time=0.7)
                self.wait_to(0.3 + 0.25 * i)

        self.wipe()
        with self.beat("b7_check"):
            self.tag("PAUSE & PREDICT: K = 1")
            lead = MathTex(r"K=1\ \Rightarrow\ \ln K=0\ \Rightarrow\ \Delta G=\ ?").scale(1.1)
            lead.move_to([0, 1.3, 0])
            fit(lead)
            self.play(Write(lead))
            self.think(2.0)
            self.wait_to(0.35)
            cells = [
                MathTex(r"K<1", color=RED), MathTex(r"\Delta G>0", color=RED), txt("not feasible", 24, RED),
                MathTex(r"K=1", color=YELLOW), MathTex(r"\Delta G=0", color=YELLOW), txt("balanced", 24, YELLOW),
                MathTex(r"K\gg 1", color=GREEN), MathTex(r"\Delta G<0", color=GREEN), txt("goes!", 24, GREEN),
            ]
            grid = VGroup(*cells).arrange_in_grid(rows=3, cols=3, buff=(0.9, 0.4),
                                                  col_alignments="lcl").move_to([0, -0.6, 0])
            fit(grid)
            for i in range(3):
                self.play(FadeIn(VGroup(*cells[3 * i:3 * i + 3]), shift=UP * 0.15), run_time=0.5)
                self.wait_to(0.5 + 0.15 * i)
            self.play(Circumscribe(VGroup(*cells[6:9]), color=GREEN))
