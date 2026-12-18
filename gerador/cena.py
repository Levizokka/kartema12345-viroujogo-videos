import math, random
import cairocffi as cairo
from rig import hx, mix, dark, light, src, lw, ink, shaded_fill, ellipse, OUT

W, H = 1080, 1920

def rr(cr, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()

def vgrad(cr, x, y, w, h, c0, c1):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    cr.rectangle(x, y, w, h); cr.set_source(g); cr.fill()

def box(cr, x, y, w, h, c, r=8, k=0.25, line=3.5):
    rr(cr, x, y, w, h, r); shaded_fill(cr, c, x, y, x + w, y + h, k); ink(cr, line)

def glow(cr, x, y, r, c, a):
    g = cairo.RadialGradient(x, y, 1, x, y, r); g.add_color_stop_rgba(0, c[0], c[1], c[2], a); g.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
    cr.rectangle(0, 0, W, H); cr.set_source(g); cr.fill()

def floor_persp(cr, top, c0, c1, lines=True, plank=False):
    vgrad(cr, 0, top, W, H - top, c0, c1)
    if lines:
        vx = W / 2
        for k in range(-8, 9):
            cr.move_to(vx + k * 40, top); cr.line_to(vx + k * 260, H); src(cr, dark(c0, 0.3), 0.25); lw(cr, 2); cr.stroke()
        y = top; step = 30
        while y < H:
            cr.move_to(0, y); cr.line_to(W, y); src(cr, dark(c0, 0.3), 0.2); lw(cr, 2); cr.stroke()
            step *= 1.35; y += step
    cr.move_to(0, top); cr.line_to(W, top); ink(cr, 4)

def plant(cr, x, y, s=1.0, t=0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * 0.32 + 0.04 * math.sin(t * 1.5 + k)
        cr.save(); cr.rotate(a + math.pi / 2)
        cr.move_to(0, 0); cr.curve_to(-26, -60, -18, -130, 0, -170); cr.curve_to(18, -130, 26, -60, 0, 0)
        shaded_fill(cr, hx("#3F9B54"), -20, 0, 20, 0, 0.35); ink(cr, 2.6)
        cr.move_to(0, -10); cr.line_to(0, -150); src(cr, hx("#2E7A40")); lw(cr, 2); cr.stroke()
        cr.restore()
    cr.move_to(-60, 0); cr.line_to(60, 0); cr.line_to(46, 110); cr.line_to(-46, 110); cr.close_path(); shaded_fill(cr, hx("#C8693F"), -60, 0, 60, 0); ink(cr, 3.5)
    rr(cr, -66, -6, 132, 24, 8); shaded_fill(cr, hx("#D9784C"), -66, 0, 66, 0); ink(cr, 3)
    cr.restore()

def phone(cr, x, y, rot=0, s=1.0, screen="#3FA9F5", audio=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    rr(cr, -30, -56, 60, 112, 12); src(cr, hx("#1C1E24")); cr.fill_preserve(); ink(cr, 3)
    rr(cr, -24, -48, 48, 92, 6); g = cairo.LinearGradient(0, -48, 0, 44); g.add_color_stop_rgb(0, *hx(screen)); g.add_color_stop_rgb(1, *dark(hx(screen), 0.3)); cr.set_source(g); cr.fill()
    if audio > 0:
        rr(cr, -20, -8, 40, 18, 8); src(cr, (1, 1, 1)); cr.fill()
        for k in range(7):
            hh = 3 + 6 * abs(math.sin(k * 1.9 + audio * 9))
            cr.rectangle(-12 + k * 4, 1 - hh / 2, 2, hh); src(cr, hx("#25D366")); cr.fill()
    cr.restore()

def bg_office(cr, t, night=False):
    wall0, wall1 = (hx("#DCE9F2"), hx("#C3D7E6")) if not night else (hx("#283353"), hx("#1C2440"))
    vgrad(cr, 0, 0, W, 1320, wall0, wall1)
    cr.rectangle(0, 1180, W, 140); src(cr, dark(wall1, 0.12)); cr.fill()
    cr.move_to(0, 1180); cr.line_to(W, 1180); src(cr, dark(wall1, 0.35)); lw(cr, 3); cr.stroke()
    wx, wy, ww, wh = 90, 200, 520, 640
    rr(cr, wx - 16, wy - 16, ww + 32, wh + 32, 12); shaded_fill(cr, hx("#F4F6F8") if not night else hx("#3B4566"), wx, wy, wx + ww, wy + wh, 0.2); ink(cr, 4)
    sky0, sky1 = (hx("#8CCBF2"), hx("#E3F3FC")) if not night else (hx("#0B1230"), hx("#27306A"))
    vgrad(cr, wx, wy, ww, wh, sky0, sky1)
    rnd = random.Random(4)
    for k in range(9):
        bw = rnd.uniform(50, 90); bh = rnd.uniform(160, 420); bx = wx + k * 60 - 20
        c = hx("#9DB4C8") if not night else hx("#1A2148")
        cr.rectangle(bx, wy + wh - bh, bw, bh); src(cr, mix(c, (1, 1, 1), 0.1 * (k % 3))); cr.fill()
        for r_ in range(int(bh / 34)):
            for c_ in range(int(bw / 22)):
                if rnd.random() < (0.5 if night else 0.35):
                    cr.rectangle(bx + 6 + c_ * 22, wy + wh - bh + 10 + r_ * 34, 10, 16)
                    src(cr, hx("#FFE9A3") if night else hx("#D7E6F2"), 0.9 if night else 0.7); cr.fill()
    if night:
        cr.arc(wx + ww - 90, wy + 100, 42, 0, 2 * math.pi); src(cr, hx("#FFF3C4")); cr.fill()
    cr.move_to(wx + ww / 2, wy); cr.line_to(wx + ww / 2, wy + wh); cr.move_to(wx, wy + wh * 0.45); cr.line_to(wx + ww, wy + wh * 0.45); src(cr, hx("#F4F6F8") if not night else hx("#3B4566")); lw(cr, 14); cr.stroke()
    if not night:
        for k in range(3):
            cr.move_to(wx + 80 + k * 140, wy); cr.line_to(wx + 260 + k * 140, wy); cr.line_to(wx + 620 + k * 140, 1320); cr.line_to(wx + 440 + k * 140, 1320); cr.close_path()
            src(cr, (1, 1, 0.9), 0.07); cr.fill()
    box(cr, 700, 300, 300, 220, hx("#FFFFFF") if not night else hx("#3A4670"), 10, 0.15)
    for k in range(4):
        hgt = 40 + k * 34
        cr.rectangle(740 + k * 60, 480 - hgt, 36, hgt); src(cr, [hx("#3498DB"), hx("#2ECC71"), hx("#F1C40F"), hx("#E74C3C")][k]); cr.fill()
    cr.move_to(735, 440); cr.line_to(800, 410); cr.line_to(860, 420); cr.line_to(960, 340); src(cr, OUT); lw(cr, 4); cr.stroke()
    box(cr, 700, 580, 300, 26, hx("#8B5A3C"), 4)
    for k in range(6):
        box(cr, 712 + k * 46, 580 - 80 - (k % 2) * 16, 36, 80 + (k % 2) * 16, [hx("#C0392B"), hx("#2980B9"), hx("#27AE60"), hx("#8E44AD"), hx("#F39C12"), hx("#16A085")][k], 4, 0.3, 2.5)
    floor_persp(cr, 1320, hx("#A9825F") if not night else hx("#4A3A2C"), hx("#7B5B40") if not night else hx("#2E241B"))
    if night:
        cr.rectangle(0, 0, W, H); src(cr, (0.05, 0.05, 0.2), 0.15); cr.fill()

def desk(cr, x, y, w=620, monitor=True, lamp=False, t=0, papers=True):
    cr.save()
    cr.move_to(x - w / 2, y); cr.line_to(x + w / 2, y); cr.line_to(x + w / 2 - 20, y + 40); cr.line_to(x - w / 2 + 20, y + 40); cr.close_path()
    shaded_fill(cr, hx("#9A6A45"), 0, y, 0, y + 40); ink(cr, 4)
    box(cr, x - w / 2 + 30, y + 40, w - 60, 180, hx("#7E5436"), 6, 0.3)
    for k in range(2):
        box(cr, x - w / 2 + 60 + k * (w / 2 - 30), y + 70, w / 2 - 90, 60, hx("#8E5F3E"), 6, 0.2, 3)
        cr.arc(x - w / 2 + 60 + k * (w / 2 - 30) + (w / 2 - 90) / 2, y + 100, 6, 0, 2 * math.pi); src(cr, hx("#E8C36A")); cr.fill()
    if monitor:
        box(cr, x + 40, y - 240, 260, 180, hx("#22252B"), 12, 0.2)
        g = cairo.LinearGradient(x + 52, y - 228, x + 288, y - 72); g.add_color_stop_rgb(0, *hx("#6DB8F0")); g.add_color_stop_rgb(1, *hx("#3E7FC9"))
        rr(cr, x + 54, y - 226, 232, 152, 6); cr.set_source(g); cr.fill()
        for k in range(4):
            rr(cr, x + 74, y - 206 + k * 30, 120 + (k % 2) * 60, 12, 6); src(cr, (1, 1, 1), 0.6); cr.fill()
        box(cr, x + 150, y - 60, 40, 60, hx("#2B2E35"), 4)
        box(cr, x + 110, y - 8, 120, 14, hx("#2B2E35"), 6)
    if papers:
        for k in range(3):
            cr.save(); cr.translate(x - 180 + k * 12, y - 6 - k * 6); cr.rotate(-0.05 * k); rr(cr, -70, -6, 140, 12, 3); src(cr, (1, 1, 1)); cr.fill_preserve(); ink(cr, 2); cr.restore()
        box(cr, x - 60, y - 70, 50, 64, hx("#E0E6EA"), 10, 0.2, 3)
        cr.arc(x - 6, y - 40, 16, -1.2, 1.2); ink(cr, 4)
    if lamp:
        glow(cr, x - 220, y - 160, 520, (1, 0.88, 0.55), 0.5)
        cr.move_to(x - 220, y); cr.line_to(x - 200, y - 200); ink(cr, 6)
        cr.move_to(x - 270, y - 190); cr.line_to(x - 150, y - 190); cr.line_to(x - 180, y - 260); cr.line_to(x - 240, y - 260); cr.close_path(); shaded_fill(cr, hx("#F1C40F"), x - 270, 0, x - 150, 0); ink(cr, 4)
    cr.restore()

def bg_kitchen(cr, t, night=True):
    vgrad(cr, 0, 0, W, 1320, hx("#3E4C7A") if night else hx("#F2E6D3"), hx("#2B3558") if night else hx("#E6D4BA"))
    for r_ in range(8):
        for c_ in range(12):
            if 520 + r_ * 70 < 1180:
                rr(cr, c_ * 92 + (r_ % 2) * 46 - 30, 520 + r_ * 70, 86, 64, 6); src(cr, (1, 1, 1), 0.07 if night else 0.35); cr.fill()
    wx, wy = 600, 180
    rr(cr, wx - 14, wy - 14, 388, 388, 12); shaded_fill(cr, hx("#6C5B7B") if night else hx("#FFFFFF"), wx, wy, wx + 360, wy + 360, 0.2); ink(cr, 4)
    vgrad(cr, wx, wy, 360, 360, hx("#0B1230") if night else hx("#9FD6F5"), hx("#27306A") if night else hx("#E6F6FF"))
    if night:
        cr.arc(wx + 250, wy + 110, 50, 0, 2 * math.pi); src(cr, hx("#FFF3C4")); cr.fill()
        cr.arc(wx + 272, wy + 96, 44, 0, 2 * math.pi); src(cr, hx("#141B45")); cr.fill()
        for sx, sy in ((wx + 60, wy + 70), (wx + 120, wy + 220), (wx + 300, wy + 280), (wx + 80, wy + 300)):
            cr.arc(sx, sy, 3 + 1.5 * math.sin(t * 3 + sx), 0, 2 * math.pi); src(cr, (1, 1, 1), 0.9); cr.fill()
    cr.move_to(wx + 180, wy); cr.line_to(wx + 180, wy + 360); cr.move_to(wx, wy + 180); cr.line_to(wx + 360, wy + 180); src(cr, hx("#6C5B7B") if night else hx("#FFFFFF")); lw(cr, 12); cr.stroke()
    for side in (-1, 1):
        cr.move_to(wx + 180 + side * 200, wy - 30); cr.curve_to(wx + 180 + side * 210, wy + 150, wx + 180 + side * 170, wy + 300, wx + 180 + side * 190, wy + 400)
        cr.line_to(wx + 180 + side * 240, wy + 400); cr.line_to(wx + 180 + side * 240, wy - 30); cr.close_path(); shaded_fill(cr, hx("#C96A6A"), 0, 0, W, 0, 0.3); ink(cr, 3)
    box(cr, 60, 380, 380, 60, hx("#8B5A3C"), 6)
    for k, c in enumerate(("#E74C3C", "#F1C40F", "#2ECC71", "#3498DB")):
        cr.arc(110 + k * 90, 360, 30, math.pi, 2 * math.pi); cr.close_path(); shaded_fill(cr, hx(c), 80 + k * 90, 330, 140 + k * 90, 360); ink(cr, 3)
    cr.move_to(540, 0); cr.line_to(540, 120); ink(cr, 4)
    cr.move_to(470, 120); cr.line_to(610, 120); cr.line_to(580, 70); cr.line_to(500, 70); cr.close_path(); shaded_fill(cr, hx("#E9B44C"), 470, 0, 610, 0); ink(cr, 3.5)
    if night:
        glow(cr, 540, 200, 700, (1, 0.85, 0.5), 0.32)
    floor_persp(cr, 1320, hx("#6B5A4A") if night else hx("#C9A27A"), hx("#3F332A") if night else hx("#9E7B58"))

def table(cr, x, y, w=700):
    cr.move_to(x - w / 2, y); cr.line_to(x + w / 2, y); cr.line_to(x + w / 2 - 30, y + 46); cr.line_to(x - w / 2 + 30, y + 46); cr.close_path()
    shaded_fill(cr, hx("#A5714A"), 0, y, 0, y + 46); ink(cr, 4)
    cr.move_to(x - w / 2 + 6, y + 10); cr.line_to(x + w / 2 - 6, y + 10); src(cr, hx("#F2E3C8"), 0.6); lw(cr, 12); cr.stroke()
    for lx in (x - w / 2 + 60, x + w / 2 - 80):
        box(cr, lx, y + 46, 26, 300, hx("#7E5436"), 4, 0.3)

def bg_street(cr, t):
    vgrad(cr, 0, 0, W, 1100, hx("#6FB8EA"), hx("#D3EEFB"))
    glow(cr, 880, 160, 420, (1, 0.97, 0.75), 0.6)
    cr.arc(880, 160, 70, 0, 2 * math.pi); src(cr, hx("#FFF4B8")); cr.fill()
    for cx, cy, sp in ((200, 260, 18), (720, 420, 10), (420, 140, 14)):
        x = (cx + t * sp) % (W + 300) - 150
        for dx, r_ in ((-60, 46), (0, 64), (60, 50), (20, 40)):
            cr.arc(x + dx, cy + (8 if dx == 20 else 0), r_, 0, 2 * math.pi)
        src(cr, (1, 1, 1), 0.95); cr.fill()
    for bx, bw, c in ((-80, 300, "#E8D2B0"), (860, 320, "#CFE3C8")):
        rr(cr, bx, 600, bw, 760, 8); shaded_fill(cr, hx(c), bx, 0, bx + bw, 0, 0.2); ink(cr, 4)
        cr.move_to(bx - 20, 610); cr.line_to(bx + bw / 2, 470); cr.line_to(bx + bw + 20, 610); cr.close_path(); shaded_fill(cr, hx("#A9503A"), 0, 470, 0, 610); ink(cr, 4)
        for k in range(2):
            box(cr, bx + 50 + k * 130, 700, 90, 120, hx("#BFE6F7"), 6, 0.1, 3)
    hx0, hw = 160, 760
    rr(cr, hx0, 520, hw, 860, 6); shaded_fill(cr, hx("#F2C27F"), hx0, 0, hx0 + hw, 0, 0.18); ink(cr, 5)
    for k in range(18):
        cr.move_to(hx0, 560 + k * 46); cr.line_to(hx0 + hw, 560 + k * 46); src(cr, dark(hx("#F2C27F"), 0.25), 0.25); lw(cr, 2); cr.stroke()
    cr.move_to(hx0 - 50, 540); cr.line_to(hx0 + hw / 2, 330); cr.line_to(hx0 + hw + 50, 540); cr.close_path(); shaded_fill(cr, hx("#C0533A"), 0, 330, 0, 540, 0.3); ink(cr, 5)
    for k in range(7):
        y = 360 + k * 26
        cr.move_to(hx0 + hw / 2 - (y - 330) * 2.1, y); cr.line_to(hx0 + hw / 2 + (y - 330) * 2.1, y); src(cr, dark(hx("#C0533A"), 0.3), 0.5); lw(cr, 3); cr.stroke()
    box(cr, 230, 860, 230, 520, hx("#7A4A2C"), 10, 0.3, 4)
    box(cr, 250, 880, 190, 220, hx("#8A5634"), 8, 0.2, 3); box(cr, 250, 1120, 190, 220, hx("#8A5634"), 8, 0.2, 3)
    cr.arc(420, 1130, 10, 0, 2 * math.pi); src(cr, hx("#F4D35E")); cr.fill_preserve(); ink(cr, 2)
    box(cr, 560, 660, 300, 300, hx("#BFE6F7"), 8, 0.1, 4)
    cr.move_to(710, 660); cr.line_to(710, 960); cr.move_to(560, 810); cr.line_to(860, 810); src(cr, hx("#FFFFFF")); lw(cr, 10); cr.stroke()
    for side in (0, 1):
        cr.move_to(560 + side * 300, 650); cr.curve_to(600 + side * 220, 720, 610 + side * 200, 820, 590 + side * 240, 900)
        cr.line_to(560 + side * 300, 900); cr.close_path(); shaded_fill(cr, hx("#E77F7F"), 0, 0, W, 0); ink(cr, 3)
    box(cr, 540, 960, 340, 40, hx("#8B5A3C"), 6)
    for k in range(5):
        cr.arc(570 + k * 70, 950, 26, math.pi, 2 * math.pi); src(cr, hx(["#E74C3C", "#F1C40F", "#E84393", "#FD9644", "#A55EEA"][k])); cr.fill()
    vgrad(cr, 0, 1380, W, 120, hx("#D7D7D7"), hx("#BDBDBD"))
    for k in range(9):
        cr.move_to(k * 130, 1380); cr.line_to(k * 130 - 40, 1500); src(cr, (0.5, 0.5, 0.5), 0.4); lw(cr, 2); cr.stroke()
    cr.move_to(0, 1380); cr.line_to(W, 1380); ink(cr, 4)
    vgrad(cr, 0, 1500, W, H - 1500, hx("#5A5A5E"), hx("#3E3E42"))
    cr.move_to(0, 1500); cr.line_to(W, 1500); ink(cr, 4)
    for k in range(6):
        rr(cr, k * 220 - 40, 1700, 130, 20, 8); src(cr, (1, 1, 1), 0.85); cr.fill()
    plant(cr, 120, 1270, 0.7, t); plant(cr, 970, 1280, 0.65, t)
    cr.move_to(1000, 1380); cr.line_to(1000, 860); src(cr, hx("#3A3A3A")); lw(cr, 14); cr.stroke()
    box(cr, 960, 830, 80, 40, hx("#3A3A3A"), 10)

def marmita(cr, x, y, s=1.0, closed=False):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-62, -26); cr.line_to(62, -26); cr.line_to(54, 26); cr.line_to(-54, 26); cr.close_path()
    g = cairo.LinearGradient(-62, 0, 62, 0); g.add_color_stop_rgb(0, *hx("#E5E9ED")); g.add_color_stop_rgb(0.5, *hx("#C3CAD1")); g.add_color_stop_rgb(1, *hx("#9EA7B0")); cr.set_source(g); cr.fill_preserve(); ink(cr, 3)
    if closed:
        rr(cr, -66, -34, 132, 14, 5); src(cr, hx("#D5DBE0")); cr.fill_preserve(); ink(cr, 3)
    else:
        ellipse(cr, -26, -20, 30, 10); src(cr, hx("#FFFFFF")); cr.fill()
        ellipse(cr, 18, -22, 20, 9); src(cr, hx("#6B3B1E")); cr.fill()
        ellipse(cr, 40, -18, 16, 8); src(cr, hx("#E8A33D")); cr.fill()
        for k in range(4):
            cr.arc(-10 + k * 9, -26, 4, 0, 2 * math.pi); src(cr, hx("#3FA34D")); cr.fill()
    cr.restore()

def stall(cr, x, y, n=8):
    box(cr, x - 270, y, 540, 40, hx("#FFFFFF"), 6, 0.15)
    for k in range(14):
        cr.rectangle(x - 260 + k * 37.5, y + 40, 20, 150); src(cr, hx("#E74C3C") if k % 2 == 0 else hx("#FFFFFF")); cr.fill()
    rr(cr, x - 270, y + 40, 540, 150, 4); ink(cr, 4)
    for k in range(n):
        marmita(cr, x - 190 + (k % 4) * 126, y - 24 - (k // 4) * 54, 0.95)

def speech(cr, x, y, w, h, tail=(0, 1), s=1.0, color=(1, 1, 1)):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rr(cr, -w / 2, -h / 2, w, h, 36)
    cr.move_to(tail[0] * w * 0.3 - 20, h / 2 - 2); cr.line_to(tail[0] * w * 0.3 + 10 * tail[1], h / 2 + 50); cr.line_to(tail[0] * w * 0.3 + 30, h / 2 - 2); cr.close_path()
    src(cr, color); cr.fill_preserve(); ink(cr, 4.5)
    rr(cr, -w / 2 + 4, -h / 2 + 4, w - 8, h - 8, 32); src(cr, color); cr.fill()
    cr.restore()

def label(cr, s, x, y, size, c=(1, 1, 1), a=1.0, center=True, bold=True, shadow=False):
    cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size); w = cr.text_extents(s)[4]
    xx = x - w / 2 if center else x
    if shadow:
        cr.move_to(xx + 4, y + 5); src(cr, (0, 0, 0), 0.4 * a); cr.show_text(s)
    cr.move_to(xx, y); src(cr, c, a); cr.show_text(s)
    cr.new_path()
    return w
