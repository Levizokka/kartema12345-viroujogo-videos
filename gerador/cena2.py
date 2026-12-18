import math, random
import cairocffi as cairo
from rig import hx, mix, dark, light, src, lw, ink, shaded_fill, ellipse, OUT
from cena import W, H, rr, vgrad, box, glow, floor_persp, plant, label

def bg_bedroom(cr, t, dark_=0.0, screen=True):
    vgrad(cr, 0, 0, W, 1320, hx("#4B3A75"), hx("#2E2450"))
    g = cairo.LinearGradient(0, 200, 0, 300)
    for st, a in ((0, 0), (0.5, 0.6), (1, 0)): g.add_color_stop_rgba(st, 0.8, 0.4, 1, a)
    cr.rectangle(0, 200, W, 100); cr.set_source(g); cr.fill()
    rr(cr, 0, 246, W, 8, 4); src(cr, hx("#E2A6FF")); cr.fill()
    wx, wy = 80, 340
    rr(cr, wx - 14, wy - 14, 368, 448, 10); shaded_fill(cr, hx("#5E4C8A"), wx, wy, wx + 340, wy + 420, 0.2); ink(cr, 4)
    vgrad(cr, wx, wy, 340, 420, hx("#0B1230"), hx("#2A2F6E"))
    cr.arc(wx + 240, wy + 110, 46, 0, 2 * math.pi); src(cr, hx("#FFF3C4")); cr.fill()
    cr.arc(wx + 262, wy + 96, 42, 0, 2 * math.pi); src(cr, hx("#141B45")); cr.fill()
    rnd = random.Random(9)
    for k in range(7):
        bw = rnd.uniform(40, 70); bh = rnd.uniform(80, 220); bx = wx + k * 50
        cr.rectangle(bx, wy + 420 - bh, bw, bh); src(cr, hx("#1A2148")); cr.fill()
        for r_ in range(int(bh / 30)):
            if rnd.random() < 0.6:
                cr.rectangle(bx + 8, wy + 430 - bh + r_ * 30, 8, 12); src(cr, hx("#FFE9A3"), 0.9); cr.fill()
    cr.move_to(wx + 170, wy); cr.line_to(wx + 170, wy + 420); src(cr, hx("#5E4C8A")); lw(cr, 10); cr.stroke()
    for k in range(3):
        box(cr, 620, 420 + k * 120, 380, 18, hx("#6B4A8A"), 4)
    for k in range(5):
        box(cr, 640 + k * 70, 380, 44, 40, [hx("#F1C40F"), hx("#E74C3C"), hx("#2ECC71"), hx("#3498DB"), hx("#E67E22")][k], 8, 0.3, 2.5)
    rr(cr, 650, 476, 100, 64, 6); src(cr, hx("#222222")); cr.fill()
    cr.arc(860, 520, 40, 0, 2 * math.pi); shaded_fill(cr, hx("#AF7AC5"), 820, 0, 900, 0); ink(cr, 3)
    box(cr, 700, 860, 400, 160, hx("#D6CDEA"), 30, 0.25)
    box(cr, 680, 980, 440, 120, hx("#7D6BA8"), 16, 0.3)
    floor_persp(cr, 1320, hx("#5B476E"), hx("#352A44"), lines=False)
    ellipse(cr, 540, 1700, 420, 90); src(cr, hx("#8E6FB5"), 0.5); cr.fill()
    if dark_ > 0:
        cr.rectangle(0, 0, W, H); src(cr, (0.02, 0, 0.08), dark_); cr.fill()

def gamer_desk(cr, x, y, t, on=True):
    box(cr, x - 300, y, 600, 40, hx("#3A2E4F"), 8, 0.2)
    for lx in (x - 270, x + 240):
        box(cr, lx, y + 40, 30, 300, hx("#2C2340"), 4, 0.2)
    box(cr, x - 150, y - 250, 300, 200, hx("#1D1D24"), 14, 0.2)
    if on:
        g = cairo.LinearGradient(x - 136, y - 236, x + 136, y - 64); g.add_color_stop_rgb(0, *hx("#5B8CFF")); g.add_color_stop_rgb(1, *hx("#C35BFF"))
        rr(cr, x - 136, y - 236, 272, 172, 8); cr.set_source(g); cr.fill()
        for k in range(5):
            cr.arc(x - 90 + k * 46, y - 150 + 30 * math.sin(t * 3 + k), 12, 0, 2 * math.pi); src(cr, (1, 1, 1), 0.6); cr.fill()
        glow(cr, x, y - 150, 500, (0.6, 0.45, 1), 0.28)
    else:
        rr(cr, x - 136, y - 236, 272, 172, 8); src(cr, hx("#101018")); cr.fill()
    box(cr, x - 20, y - 52, 40, 52, hx("#2B2E35"), 4)
    for k in range(3):
        rr(cr, x + 180 + k * 14, y - 6, 10, 6, 2); src(cr, hx("#7CFC9A")); cr.fill()

def console(cr, x, y, rot=0, s=1.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.move_to(-80, -20); cr.curve_to(-80, -44, 80, -44, 80, -20); cr.curve_to(100, 30, 70, 50, 50, 30); cr.line_to(-50, 30); cr.curve_to(-70, 50, -100, 30, -80, -20); cr.close_path()
    shaded_fill(cr, hx("#2D2D38"), -80, -40, 80, 40); ink(cr, 4)
    cr.arc(-44, -6, 13, 0, 2 * math.pi); src(cr, hx("#4A4A58")); cr.fill_preserve(); ink(cr, 2.5)
    for dx, dy, c in ((40, -16, "#E74C3C"), (56, -2, "#2ECC71"), (24, -2, "#3498DB"), (40, 12, "#F1C40F")):
        cr.arc(dx, dy, 7, 0, 2 * math.pi); src(cr, hx(c)); cr.fill()
    cr.restore()

def trash(cr, x, y):
    cr.move_to(x - 80, y - 200); cr.line_to(x + 80, y - 200); cr.line_to(x + 64, y); cr.line_to(x - 64, y); cr.close_path(); shaded_fill(cr, hx("#8A969E"), x - 80, 0, x + 80, 0, 0.35); ink(cr, 4)
    for dx in (-36, 0, 36):
        cr.move_to(x + dx, y - 180); cr.line_to(x + dx * 0.85, y - 20); src(cr, hx("#5D6D73")); lw(cr, 5); cr.stroke()
    rr(cr, x - 94, y - 222, 188, 28, 10); shaded_fill(cr, hx("#A3AFB6"), x - 94, 0, x + 94, 0); ink(cr, 3.5)

def bg_pool(cr, t):
    vgrad(cr, 0, 0, W, 900, hx("#69B7EC"), hx("#D7F0FC"))
    glow(cr, 860, 150, 400, (1, 0.97, 0.75), 0.6)
    cr.arc(860, 150, 64, 0, 2 * math.pi); src(cr, hx("#FFF4B8")); cr.fill()
    for cx, cy, sp in ((200, 230, 14), (640, 330, 9)):
        x = (cx + t * sp) % (W + 300) - 150
        for dx, r_ in ((-60, 44), (0, 60), (60, 46)):
            cr.arc(x + dx, cy, r_, 0, 2 * math.pi)
        src(cr, (1, 1, 1), 0.95); cr.fill()
    for cx in (130, 950):
        cr.move_to(cx - 12, 1020); cr.curve_to(cx - 18, 800, cx, 640, cx + 10, 520); cr.line_to(cx + 30, 520); cr.curve_to(cx + 20, 640, cx + 6, 800, cx + 14, 1020); cr.close_path()
        shaded_fill(cr, hx("#9C6B3F"), cx - 20, 0, cx + 30, 0); ink(cr, 3)
        for k in range(8):
            a = -math.pi / 2 + (k - 3.5) * 0.42 + 0.05 * math.sin(t * 1.5 + k)
            cr.save(); cr.translate(cx + 20, 520); cr.rotate(a)
            cr.move_to(0, 0); cr.curve_to(60, -40, 140, -30, 200, 20); cr.curve_to(140, 0, 60, 10, 0, 0)
            shaded_fill(cr, hx("#3E9E4F"), 0, -30, 0, 20); ink(cr, 2.5); cr.restore()
    vgrad(cr, 0, 900, W, 140, hx("#F5FAFC"), hx("#DDEBF0"))
    for k in range(14):
        cr.move_to(k * 84, 900); cr.line_to(k * 84 - 20, 1040); src(cr, hx("#B9D3DD")); lw(cr, 3); cr.stroke()
    cr.move_to(0, 1040); cr.line_to(W, 1040); ink(cr, 5)
    g = cairo.LinearGradient(0, 1040, 0, H); g.add_color_stop_rgb(0, *hx("#46C0EE")); g.add_color_stop_rgb(1, *hx("#1A68AE"))
    cr.rectangle(0, 1040, W, H - 1040); cr.set_source(g); cr.fill()
    for k in range(10):
        y = 1100 + k * 85
        cr.move_to(0, y)
        for x in range(0, W + 30, 30):
            cr.line_to(x, y + 7 * math.sin(x * 0.02 + t * 2.5 + k * 1.3))
        src(cr, (1, 1, 1), 0.3); lw(cr, 3); cr.stroke()
    for k in range(16):
        ellipse(cr, (k * 137 + t * 40) % W, 1200 + (k * 211) % 700, 40, 6, 0.2); src(cr, (1, 1, 1), 0.18); cr.fill()
    for ly in (1330, 1610):
        for x in range(10, W, 44):
            cr.arc(x, ly + 4 * math.sin(t * 2 + x * 0.05), 14, 0, 2 * math.pi); src(cr, hx("#E74C3C") if (x // 44) % 2 else hx("#FFFFFF")); cr.fill_preserve(); src(cr, OUT); lw(cr, 2); cr.stroke()

def swimmer(cr, P, x, y, t, expr, cap="#2E86C1", speed=1.0, floaties=False, goggles=True):
    from rig import head
    for k in range(3):
        r_ = 80 + k * 40 + (t * 60 * speed) % 40
        ellipse(cr, x, y + 70, r_, r_ * 0.22); src(cr, (1, 1, 1), max(0, 0.55 - k * 0.18)); lw(cr, 4); cr.stroke()
    a = t * 6 * speed
    for side, ph in ((-1, 0), (1, math.pi)):
        ax = x + side * 110 + math.cos(a + ph) * 30
        ay = y + 40 - max(0, math.sin(a + ph)) * 110
        cr.move_to(x + side * 60, y + 70); cr.line_to(ax, ay); src(cr, OUT); lw(cr, 34); cr.stroke()
        cr.move_to(x + side * 60, y + 70); cr.line_to(ax, ay); src(cr, P["skin"]); lw(cr, 27); cr.stroke()
        if ay < y - 20:
            for s_ in range(5):
                cr.arc(ax + (s_ - 2) * 14, ay - 24 - (s_ % 2) * 12, 7, 0, 2 * math.pi); src(cr, (1, 1, 1), 0.9); cr.fill()
    Q = dict(P); Q["hair_back"] = None; Q["extra"] = None
    def capf(cr, P):
        cr.move_to(-96, 0); cr.curve_to(-104, -110, -40, -132, 0, -130); cr.curve_to(40, -132, 104, -110, 96, 0)
        cr.curve_to(70, -40, -70, -40, -96, 0); cr.close_path(); shaded_fill(cr, hx(cap), -96, -130, 96, 0, 0.3); ink(cr, 4)
        if goggles:
            cr.move_to(-96, -52); cr.line_to(96, -52); src(cr, OUT); lw(cr, 6); cr.stroke()
            for s_ in (-1, 1):
                ellipse(cr, s_ * 34, -52, 26, 18); src(cr, hx("#7FD3F7"), 0.95); cr.fill_preserve(); ink(cr, 4)
    Q["hair_front"] = capf
    cr.save(); cr.translate(x, y); cr.scale(0.7, 0.7); head(cr, 0, 0, Q, expr, t); cr.restore()
    if floaties:
        for side in (-1, 1):
            cr.arc(x + side * 120, y + 60, 40, 0, 2 * math.pi); shaded_fill(cr, hx("#FF8C42"), x + side * 120 - 40, 0, x + side * 120 + 40, 0); ink(cr, 4)
            cr.arc(x + side * 120, y + 60, 15, 0, 2 * math.pi); src(cr, hx("#2F9AD6")); cr.fill()
    g = cairo.LinearGradient(0, y + 60, 0, y + 160); g.add_color_stop_rgba(0, 0.18, 0.6, 0.85, 0.85); g.add_color_stop_rgba(1, 0.12, 0.45, 0.75, 0.9)
    cr.rectangle(x - 180, y + 64, 360, 120); cr.set_source(g); cr.fill()
    cr.move_to(x - 180, y + 64)
    for xx in range(-180, 181, 18):
        cr.line_to(x + xx, y + 64 + 6 * math.sin(xx * 0.1 + t * 6))
    src(cr, (1, 1, 1), 0.75); lw(cr, 4); cr.stroke()

def car(cr, x, y, t, driver=None, dexpr="neutral", passenger=None, pexpr="neutral", bounce=0.0, color="#F3F5F7"):
    from rig import head
    y = y - abs(math.sin(t * 9)) * bounce
    ellipse(cr, x, y + 120, 360, 30); src(cr, (0, 0, 0), 0.25); cr.fill()
    cr.move_to(x - 360, y + 40); cr.curve_to(x - 370, y - 40, x - 330, y - 90, x - 240, y - 100)
    cr.line_to(x - 170, y - 230); cr.curve_to(x - 140, y - 270, x + 120, y - 270, x + 160, y - 230)
    cr.line_to(x + 260, y - 100); cr.curve_to(x + 340, y - 96, x + 370, y - 50, x + 360, y + 40); cr.close_path()
    shaded_fill(cr, hx(color), x, y - 260, x, y + 40, 0.3); ink(cr, 5)
    cr.move_to(x - 210, y - 106); cr.line_to(x - 150, y - 218); cr.curve_to(x - 120, y - 246, x - 20, y - 246, x - 10, y - 240); cr.line_to(x - 10, y - 106); cr.close_path(); src(cr, hx("#BDE7FA")); cr.fill_preserve(); ink(cr, 4)
    cr.move_to(x + 10, y - 106); cr.line_to(x + 10, y - 240); cr.curve_to(x + 60, y - 246, x + 120, y - 244, x + 140, y - 222); cr.line_to(x + 220, y - 106); cr.close_path(); src(cr, hx("#BDE7FA")); cr.fill_preserve(); ink(cr, 4)
    for who, ex, wx in ((passenger, pexpr, x - 110), (driver, dexpr, x + 100)):
        if who:
            cr.save(); cr.move_to(x - 210, y - 106); cr.line_to(x - 150, y - 222); cr.curve_to(x - 100, y - 250, x + 120, y - 250, x + 140, y - 222); cr.line_to(x + 220, y - 106); cr.close_path(); cr.clip()
            cr.save(); cr.translate(wx, y - 150); cr.scale(0.55, 0.55); head(cr, 0, 0, who, ex, t); cr.restore(); cr.restore()
    cr.move_to(x - 200, y - 112); cr.curve_to(x - 60, y - 124, x + 60, y - 124, x + 210, y - 112); src(cr, (1, 1, 1), 0.4); lw(cr, 6); cr.stroke()
    cr.move_to(x - 10, y - 100); cr.line_to(x - 10, y + 30); src(cr, dark(hx(color), 0.3)); lw(cr, 3); cr.stroke()
    rr(cr, x - 70, y - 60, 40, 12, 6); src(cr, dark(hx(color), 0.4)); cr.fill()
    rr(cr, x + 70, y - 60, 40, 12, 6); cr.fill()
    rr(cr, x - 370, y - 30, 50, 34, 10); src(cr, hx("#FFE08A")); cr.fill_preserve(); ink(cr, 3)
    rr(cr, x + 320, y - 30, 44, 34, 10); src(cr, hx("#E74C3C")); cr.fill_preserve(); ink(cr, 3)
    rr(cr, x - 90, y - 300, 180, 46, 10); shaded_fill(cr, hx("#E74C3C"), x - 90, 0, x + 90, 0); ink(cr, 4)
    label(cr, "AUTOESCOLA", x, y - 268, 26, (1, 1, 1))
    for wx in (x - 210, x + 220):
        cr.arc(wx, y + 50, 76, 0, 2 * math.pi); src(cr, hx("#26262A")); cr.fill_preserve(); ink(cr, 4)
        cr.arc(wx, y + 50, 38, 0, 2 * math.pi); shaded_fill(cr, hx("#C9CED3"), wx - 38, 0, wx + 38, 0); ink(cr, 3)
        for k in range(5):
            a = t * 8 + k * 2 * math.pi / 5
            cr.move_to(wx, y + 50); cr.line_to(wx + math.cos(a) * 32, y + 50 + math.sin(a) * 32); src(cr, hx("#8A9096")); lw(cr, 4); cr.stroke()

def cone(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-40, 0); cr.line_to(40, 0); cr.line_to(10, -130); cr.line_to(-10, -130); cr.close_path(); shaded_fill(cr, hx("#F07A1F"), -40, 0, 40, 0); ink(cr, 3.5)
    cr.move_to(-26, -50); cr.line_to(26, -50); cr.line_to(20, -80); cr.line_to(-20, -80); cr.close_path(); src(cr, (1, 1, 1)); cr.fill()
    rr(cr, -54, -8, 108, 16, 6); shaded_fill(cr, hx("#E06A10"), -54, 0, 54, 0); ink(cr, 3)
    cr.restore()

def calendar(cr, x, y, n, t):
    for k in range(n):
        cx = x + (k % 4) * 120; cy = y + (k // 4) * 130
        box(cr, cx, cy, 100, 110, hx("#FFFFFF"), 10, 0.1, 3.5)
        rr(cr, cx, cy, 100, 30, 10); src(cr, hx("#E74C3C")); cr.fill()
        cr.move_to(cx + 22, cy + 72); cr.line_to(cx + 44, cy + 92); cr.line_to(cx + 80, cy + 50); src(cr, hx("#27AE60")); lw(cr, 9); cr.stroke()

def clock(cr, x, y, t, sp=8):
    cr.arc(x, y, 64, 0, 2 * math.pi); shaded_fill(cr, hx("#FFFFFF"), x - 64, y - 64, x + 64, y + 64, 0.15); ink(cr, 5)
    for k in range(12):
        a = k * math.pi / 6
        cr.move_to(x + math.cos(a) * 52, y + math.sin(a) * 52); cr.line_to(x + math.cos(a) * 58, y + math.sin(a) * 58); src(cr, OUT); lw(cr, 3); cr.stroke()
    for a, l_, w_ in ((t * sp, 46, 5), (t * sp / 12, 30, 8)):
        cr.move_to(x, y); cr.line_to(x + math.sin(a) * l_, y - math.cos(a) * l_); src(cr, OUT); lw(cr, w_); cr.stroke()

def book(cr, x, y, s=1.0, c="#2E86C1"):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for side in (-1, 1):
        cr.move_to(0, 0); cr.curve_to(side * 40, -16, side * 80, -14, side * 100, -4); cr.line_to(side * 100, -100); cr.curve_to(side * 80, -110, side * 40, -112, 0, -96); cr.close_path()
        src(cr, hx("#FDFBF5")); cr.fill_preserve(); ink(cr, 3.5)
        for k in range(5):
            cr.move_to(side * 16, -80 + k * 14); cr.line_to(side * 86, -80 + k * 14); src(cr, hx("#B5BCC2")); lw(cr, 2.5); cr.stroke()
    cr.move_to(-104, 0); cr.curve_to(-60, -8, 60, -8, 104, 0); cr.line_to(104, 8); cr.curve_to(60, 2, -60, 2, -104, 8); cr.close_path(); src(cr, hx(c)); cr.fill_preserve(); ink(cr, 3)
    cr.restore()

def mop(cr, x, y, rot):
    cr.save(); cr.translate(x, y); cr.rotate(rot)
    rr(cr, -8, -300, 16, 300, 6); shaded_fill(cr, hx("#C9913E"), -8, 0, 8, 0); ink(cr, 3)
    rr(cr, -70, -6, 140, 26, 8); shaded_fill(cr, hx("#2E86C1"), -70, 0, 70, 0); ink(cr, 3)
    for k in range(12):
        cr.move_to(-62 + k * 11, 20); cr.line_to(-64 + k * 11, 50); src(cr, hx("#D6EAF8")); lw(cr, 6); cr.stroke()
    cr.restore()

def bucket(cr, x, y):
    cr.move_to(x - 60, y - 100); cr.line_to(x + 60, y - 100); cr.line_to(x + 48, y); cr.line_to(x - 48, y); cr.close_path(); shaded_fill(cr, hx("#F1C40F"), x - 60, 0, x + 60, 0); ink(cr, 4)
    ellipse(cr, x, y - 100, 60, 14); src(cr, hx("#7FD3F7")); cr.fill_preserve(); ink(cr, 3)
    cr.arc(x, y - 100, 64, math.pi, 2 * math.pi); src(cr, OUT); lw(cr, 4); cr.stroke()

def diploma(cr, x, y, rot=-0.2, s=1.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    rr(cr, -120, -28, 240, 56, 28); shaded_fill(cr, hx("#FFF6DC"), 0, -28, 0, 28); ink(cr, 4)
    rr(cr, -14, -32, 28, 64, 4); src(cr, hx("#C0392B")); cr.fill_preserve(); ink(cr, 3)
    cr.restore()

def grad_cap(cr, x, y, rot=-0.1):
    cr.save(); cr.translate(x, y); cr.rotate(rot)
    rr(cr, -64, 0, 128, 54, 10); src(cr, hx("#22303C")); cr.fill_preserve(); ink(cr, 3.5)
    cr.move_to(-130, 0); cr.line_to(0, -56); cr.line_to(130, 0); cr.line_to(0, 56); cr.close_path(); shaded_fill(cr, hx("#2C3E50"), -130, 0, 130, 0); ink(cr, 4)
    cr.move_to(0, 0); cr.line_to(100, 10); cr.line_to(110, 90); src(cr, hx("#F1C40F")); lw(cr, 6); cr.stroke()
    cr.restore()

def medal(cr, x, y):
    cr.move_to(x - 30, y - 70); cr.line_to(x, y - 16); cr.line_to(x + 30, y - 70); src(cr, hx("#E74C3C")); lw(cr, 14); cr.stroke()
    cr.arc(x, y + 10, 40, 0, 2 * math.pi); shaded_fill(cr, hx("#F5C518"), x - 40, 0, x + 40, 0); ink(cr, 4)
    cr.arc(x, y + 10, 24, 0, 2 * math.pi); src(cr, hx("#B7950B")); lw(cr, 4); cr.stroke()
