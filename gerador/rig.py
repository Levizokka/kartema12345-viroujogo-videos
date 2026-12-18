import math
import cairocffi as cairo

OUT = (0.13, 0.08, 0.07)

def hx(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def mix(a, b, k):
    return tuple(a[i] * (1 - k) + b[i] * k for i in range(3))

def dark(c, k=0.22):
    return mix(c, (0.12, 0.05, 0.12), k)

def light(c, k=0.25):
    return mix(c, (1, 0.97, 0.9), k)

def src(cr, c, a=1.0):
    cr.set_source_rgba(c[0], c[1], c[2], a)

def lw(cr, w):
    cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)

def ink(cr, w=4.0):
    src(cr, OUT); lw(cr, w); cr.stroke()

def shaded_fill(cr, base, x0, y0, x1, y1, k=0.28, preserve=True):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    l, d = light(base, 0.12), dark(base, k)
    g.add_color_stop_rgb(0, *l); g.add_color_stop_rgb(0.55, *base); g.add_color_stop_rgb(1, *d)
    cr.set_source(g)
    cr.fill_preserve() if preserve else cr.fill()

def ellipse(cr, x, y, rx, ry, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(rx, ry); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()

def limb(cr, pts, w0, w1, color, sleeve=None, sleeve_len=0.0):
    (x0, y0), (x1, y1), (x2, y2) = pts
    def seg(a, b, wa, wb, col):
        ax, ay = a; bx, by = b
        ang = math.atan2(by - ay, bx - ax); nx, ny = -math.sin(ang), math.cos(ang)
        cr.move_to(ax + nx * wa, ay + ny * wa); cr.line_to(bx + nx * wb, by + ny * wb)
        cr.arc_negative(bx, by, wb, ang + math.pi / 2, ang - math.pi / 2)
        cr.line_to(ax - nx * wa, ay - ny * wa)
        cr.arc_negative(ax, ay, wa, ang - math.pi / 2, ang - 3 * math.pi / 2)
        cr.close_path()
        shaded_fill(cr, col, ax - nx * wa, ay - ny * wa, ax + nx * wa, ay + ny * wa, 0.3)
        ink(cr, 3.6)
    wm = (w0 + w1) / 2
    seg((x0, y0), (x1, y1), w0, wm, sleeve if sleeve and sleeve_len >= 1 else color)
    seg((x1, y1), (x2, y2), wm, w1, sleeve if sleeve and sleeve_len >= 2 else color)

def hand(cr, x, y, ang, skin, pose="open", s=1.0):
    cr.save(); cr.translate(x, y); cr.rotate(ang); cr.scale(s, s)
    if pose == "fist":
        ellipse(cr, 14, 0, 22, 19); shaded_fill(cr, skin, 0, -20, 0, 20); ink(cr, 3.4)
        for k in range(3):
            cr.move_to(26, -11 + k * 8); cr.line_to(34, -10 + k * 8); src(cr, dark(skin, 0.5)); lw(cr, 2.4); cr.stroke()
    elif pose == "point":
        ellipse(cr, 12, 0, 20, 17); shaded_fill(cr, skin, 0, -18, 0, 18); ink(cr, 3.4)
        cr.move_to(26, -6); cr.line_to(56, -6); cr.arc(56, -1, 5, -math.pi / 2, math.pi / 2); cr.line_to(26, 4); cr.close_path(); shaded_fill(cr, skin, 0, -8, 0, 6); ink(cr, 3)
    else:
        ellipse(cr, 10, 0, 19, 17); shaded_fill(cr, skin, 0, -18, 0, 18); ink(cr, 3.4)
        for k, (fa, fl) in enumerate(((-0.55, 26), (-0.18, 30), (0.16, 29), (0.5, 24))):
            cr.save(); cr.translate(18, 0); cr.rotate(fa)
            cr.move_to(6, -5); cr.line_to(fl, -4.5); cr.arc(fl, 0, 4.5, -math.pi / 2, math.pi / 2); cr.line_to(6, 5); cr.close_path()
            shaded_fill(cr, skin, 0, -5, 0, 5); ink(cr, 2.6); cr.restore()
        cr.save(); cr.rotate(-1.4); cr.move_to(4, -5); cr.line_to(26, -5); cr.arc(26, 0, 5, -math.pi / 2, math.pi / 2); cr.line_to(4, 5); cr.close_path(); shaded_fill(cr, skin, 0, -5, 0, 5); ink(cr, 2.6); cr.restore()
    cr.restore()

def eyes(cr, x, y, P, expr, t, look=(0, 0)):
    blink = ((t + P.get("bseed", 0)) % 3.7) < 0.11 or expr in ("laugh", "content")
    for side in (-1, 1):
        ex = x + side * 34
        if blink:
            cr.move_to(ex - 18, y); cr.curve_to(ex - 8, y + (9 if expr != "laugh" else -10), ex + 8, y + (9 if expr != "laugh" else -10), ex + 18, y)
            ink(cr, 4.2); continue
        oh = {"shock": 19, "sad": 12, "angry": 11, "smirk": 10 if side > 0 else 14}.get(expr, 15)
        cr.move_to(ex - 19, y); cr.curve_to(ex - 12, y - oh * 1.3, ex + 12, y - oh * 1.3, ex + 19, y)
        cr.curve_to(ex + 12, y + oh * 0.9, ex - 12, y + oh * 0.9, ex - 19, y); cr.close_path()
        src(cr, (1, 1, 1)); cr.fill_preserve(); src(cr, OUT); lw(cr, 2.4); cr.stroke()
        cr.save()
        cr.move_to(ex - 19, y); cr.curve_to(ex - 12, y - oh * 1.3, ex + 12, y - oh * 1.3, ex + 19, y)
        cr.curve_to(ex + 12, y + oh * 0.9, ex - 12, y + oh * 0.9, ex - 19, y); cr.close_path(); cr.clip()
        ix, iy = ex + look[0] * 6, y + look[1] * 4 + 1
        r = 11 if expr != "shock" else 8
        g = cairo.RadialGradient(ix, iy, 1, ix, iy, r); g.add_color_stop_rgb(0, *light(P["iris"], 0.35)); g.add_color_stop_rgb(1, *dark(P["iris"], 0.35))
        cr.arc(ix, iy, r, 0, 2 * math.pi); cr.set_source(g); cr.fill()
        cr.arc(ix, iy, r * 0.48, 0, 2 * math.pi); src(cr, (0.05, 0.03, 0.03)); cr.fill()
        cr.arc(ix + 4, iy - 4, 3.4, 0, 2 * math.pi); src(cr, (1, 1, 1)); cr.fill()
        cr.arc(ix - 3, iy + 4, 1.6, 0, 2 * math.pi); src(cr, (1, 1, 1), 0.8); cr.fill()
        cr.restore()
        cr.move_to(ex - 20, y + 1); cr.curve_to(ex - 12, y - oh * 1.35, ex + 12, y - oh * 1.35, ex + 21, y - 1); ink(cr, 4.6)
        if P.get("lashes"):
            for k in range(3):
                bx = ex + side * (10 + k * 5); by = y - oh * 1.0 + k * 3
                cr.move_to(bx, by); cr.line_to(bx + side * 8, by - 6); ink(cr, 2.6)
    bx = {"angry": (6, -1), "sad": (-6, 1), "shock": (-14, 0)}.get(expr, (0, 0))
    for side in (-1, 1):
        ex = x + side * 34
        tilt = {"angry": side * -7, "sad": side * 7, "smirk": (side * -4 if side > 0 else 3)}.get(expr, 0)
        cr.move_to(ex - 16, y - 30 + bx[0] - tilt); cr.curve_to(ex - 6, y - 38 + bx[0], ex + 6, y - 38 + bx[0], ex + 16, y - 30 + bx[0] + tilt)
        src(cr, P["brow"]); lw(cr, 6); cr.stroke()

def mouth(cr, x, y, expr, open_=0.0):
    if expr in ("talk",) or open_ > 0.05:
        o = 4 + open_ * 22
        cr.move_to(x - 16, y); cr.curve_to(x - 12, y + o * 1.2, x + 12, y + o * 1.2, x + 16, y)
        cr.curve_to(x + 8, y - 3, x - 8, y - 3, x - 16, y); cr.close_path()
        src(cr, (0.42, 0.1, 0.12)); cr.fill_preserve(); ink(cr, 3.2)
        if o > 10:
            ellipse(cr, x, y + o * 0.75, 8, 4); src(cr, (0.93, 0.45, 0.5)); cr.fill()
        return
    if expr in ("happy", "content"):
        cr.move_to(x - 22, y - 2); cr.curve_to(x - 10, y + 14, x + 10, y + 14, x + 22, y - 2); ink(cr, 4)
    elif expr == "laugh":
        cr.move_to(x - 26, y - 4); cr.curve_to(x - 20, y + 36, x + 20, y + 36, x + 26, y - 4); cr.close_path()
        src(cr, (0.42, 0.1, 0.12)); cr.fill_preserve(); ink(cr, 3.4)
        cr.move_to(x - 22, y - 2); cr.line_to(x + 22, y - 2); cr.line_to(x + 18, y + 6); cr.line_to(x - 18, y + 6); cr.close_path(); src(cr, (1, 1, 1)); cr.fill()
        ellipse(cr, x, y + 22, 11, 6); src(cr, (0.93, 0.45, 0.5)); cr.fill()
    elif expr == "sad":
        cr.move_to(x - 18, y + 8); cr.curve_to(x - 8, y - 4, x + 8, y - 4, x + 18, y + 8); ink(cr, 4)
    elif expr == "shock":
        ellipse(cr, x, y + 8, 13, 17); src(cr, (0.42, 0.1, 0.12)); cr.fill_preserve(); ink(cr, 3.4)
    elif expr == "angry":
        cr.move_to(x - 18, y + 6); cr.curve_to(x - 6, y, x + 6, y, x + 18, y + 6); ink(cr, 4.2)
    elif expr == "smirk":
        cr.move_to(x - 16, y + 4); cr.curve_to(x, y + 8, x + 12, y + 4, x + 22, y - 8); ink(cr, 4)
    elif expr == "sheepish":
        cr.move_to(x - 16, y + 4); cr.curve_to(x - 6, y - 2, x + 6, y + 10, x + 16, y + 2); ink(cr, 3.6)
    else:
        cr.move_to(x - 14, y + 2); cr.curve_to(x - 4, y + 6, x + 4, y + 6, x + 14, y + 2); ink(cr, 3.6)

def head(cr, x, y, P, expr, t, open_=0.0, tilt=0.0, look=(0, 0)):
    skin = P["skin"]
    cr.save(); cr.translate(x, y); cr.rotate(tilt)
    for side in (-1, 1):
        ellipse(cr, side * 88, 10, 16, 22); shaded_fill(cr, skin, side * 80, 0, side * 100, 30); ink(cr, 3.6)
        cr.move_to(side * 86, 0); cr.curve_to(side * 94, 6, side * 92, 18, side * 86, 22); src(cr, dark(skin, 0.4)); lw(cr, 2.4); cr.stroke()
    cr.move_to(0, -112); cr.curve_to(62, -112, 94, -70, 92, -10); cr.curve_to(90, 50, 52, 100, 0, 104)
    cr.curve_to(-52, 100, -90, 50, -92, -10); cr.curve_to(-94, -70, -62, -112, 0, -112); cr.close_path()
    g = cairo.RadialGradient(-30, -40, 10, 0, 0, 125)
    g.add_color_stop_rgb(0, *light(skin, 0.18)); g.add_color_stop_rgb(0.6, *skin); g.add_color_stop_rgb(1, *dark(skin, 0.3))
    cr.set_source(g); cr.fill_preserve(); ink(cr, 4.4)
    for side in (-1, 1):
        ellipse(cr, side * 52, 36, 18, 10); src(cr, (1, 0.45, 0.5), 0.32); cr.fill()
    cr.move_to(2, 6); cr.curve_to(10, 22, 8, 32, -4, 34); src(cr, dark(skin, 0.45)); lw(cr, 3.2); cr.stroke()
    eyes(cr, 0, -8, P, expr, t, look)
    mouth(cr, 0, 58, expr, open_)
    if P.get("hair_front"):
        P["hair_front"](cr, P)
    if P.get("extra"):
        P["extra"](cr, P, expr)
    cr.restore()

def torso(cr, x, y, P):
    cr.move_to(x - 18, y - 30); cr.line_to(x + 18, y - 30); cr.line_to(x + 20, y + 10); cr.line_to(x - 20, y + 10); cr.close_path()
    shaded_fill(cr, dark(P["skin"], 0.1), x - 20, 0, x + 20, 0); ink(cr, 3.4)
    sw = P.get("shoulder", 96); wa = P.get("waist", 74); h = P.get("torso_h", 210)
    cr.move_to(x - sw, y + 18); cr.curve_to(x - sw * 0.5, y - 4, x + sw * 0.5, y - 4, x + sw, y + 18)
    cr.curve_to(x + sw + 6, y + h * 0.5, x + wa + 6, y + h * 0.8, x + wa, y + h)
    cr.line_to(x - wa, y + h); cr.curve_to(x - wa - 6, y + h * 0.8, x - sw - 6, y + h * 0.5, x - sw, y + 18); cr.close_path()
    shaded_fill(cr, P["shirt"], x - sw, 0, x + sw, 0, 0.32); ink(cr, 4.4)
    if P.get("top_detail"):
        P["top_detail"](cr, P, x, y, h)
    cr.move_to(x - 22, y + 4); cr.curve_to(x - 8, y + 22, x + 8, y + 22, x + 22, y + 4); src(cr, dark(P["shirt"], 0.4)); lw(cr, 3); cr.stroke()
    for k in (-1, 1):
        cr.move_to(x + k * sw * 0.55, y + h * 0.35); cr.curve_to(x + k * sw * 0.45, y + h * 0.55, x + k * sw * 0.5, y + h * 0.7, x + k * sw * 0.4, y + h * 0.85)
        src(cr, dark(P["shirt"], 0.35), 0.6); lw(cr, 2.4); cr.stroke()
    return sw, h

def person(cr, P, x, y, t, expr="neutral", talk=0.0, la=(0.25, 0.25), ra=(0.25, 0.25), lpose="open", rpose="open",
           walk=0.0, bob=0.0, tilt=0.0, look=(0, 0), sc=1.0, seated=False, shadow=True):
    cr.save(); cr.translate(x, y); cr.scale(sc, sc)
    y0 = -bob
    h = P.get("torso_h", 210); legl = P.get("leg", 230)
    hipy = y0 + h
    if shadow:
        cr.save(); cr.translate(0, hipy + legl + 18); cr.scale(1, 0.18); cr.arc(0, 0, 130, 0, 2 * math.pi); cr.restore(); src(cr, (0, 0, 0), 0.2); cr.fill()
    sw = math.sin(walk * 2 * math.pi) * 0.4 if walk else 0.0
    if not seated:
        for side, ph in ((-1, sw), (1, -sw)):
            hx0 = side * 34
            kx, ky = hx0 + math.sin(ph) * legl * 0.5, hipy + math.cos(ph) * legl * 0.5
            fx, fy = kx + math.sin(ph * 0.4) * legl * 0.5, ky + legl * 0.5
            limb(cr, ((hx0, hipy - 10), (kx, ky), (fx, fy)), 34, 24, P["pants"])
            cr.move_to(fx - 30 + side * 10, fy - 8); cr.curve_to(fx - 30 + side * 10, fy - 30, fx + 36 + side * 10, fy - 24, fx + 40 + side * 10, fy + 6)
            cr.line_to(fx - 30 + side * 10, fy + 10); cr.close_path(); shaded_fill(cr, P["shoes"], 0, fy - 30, 0, fy + 10); ink(cr, 3.6)
    hy = y0 - 120
    if P.get("hair_back"):
        cr.save(); cr.translate(0, hy); cr.rotate(tilt); P["hair_back"](cr, P); cr.restore()
    swd, th = torso(cr, 0, y0, P)
    def arm(side, a, pose):
        sa, ea = a
        sx, sy = side * (swd - 14), y0 + 34
        L = P.get("arm", 120)
        ex, ey = sx + math.sin(sa) * L * side, sy + math.cos(sa) * L
        ang2 = sa + ea
        hx2, hy2 = ex + math.sin(ang2) * L * 0.95 * side, ey + math.cos(ang2) * L * 0.95
        limb(cr, ((sx, sy), (ex, ey), (hx2, hy2)), 25, 18, P["skin"], P.get("sleeve", P["shirt"]), P.get("sleeve_len", 1))
        ha = math.atan2(hy2 - ey, hx2 - ex)
        hand(cr, hx2, hy2, ha, P["skin"], pose)
        return hx2, hy2
    lh = arm(-1, la, lpose)
    rh = arm(1, ra, rpose)
    head(cr, 0, hy, P, expr, t, talk, tilt, look)
    cr.restore()
    return (x + lh[0] * sc, y + lh[1] * sc), (x + rh[0] * sc, y + rh[1] * sc), y + hy * sc

def hair_bun(color):
    def back(cr, P):
        cr.arc(0, -128, 46, 0, 2 * math.pi); shaded_fill(cr, color, -40, -170, 40, -90); ink(cr, 4)
        cr.move_to(-96, -10); cr.curve_to(-110, -100, -60, -132, 0, -132); cr.curve_to(60, -132, 110, -100, 96, -10); cr.close_path(); shaded_fill(cr, color, -96, -130, 96, 0); ink(cr, 4)
    def front(cr, P):
        cr.move_to(-94, -6); cr.curve_to(-100, -96, -50, -124, 0, -122); cr.curve_to(54, -124, 100, -96, 94, -6)
        cr.curve_to(80, -60, 40, -86, 4, -82); cr.curve_to(-30, -70, -70, -60, -94, -6); cr.close_path()
        shaded_fill(cr, color, -94, -120, 94, -20); ink(cr, 4)
        for k in range(4):
            cr.move_to(-60 + k * 34, -104); cr.curve_to(-50 + k * 34, -96, -44 + k * 34, -86, -40 + k * 34, -76); src(cr, light(color, 0.35), 0.7); lw(cr, 2.6); cr.stroke()
    return back, front

def hair_short(color, spiky=False):
    def front(cr, P):
        cr.move_to(-94, -10); cr.curve_to(-104, -110, -40, -136, 10, -128)
        if spiky:
            for k in range(6):
                cr.line_to(-70 + k * 30, -146 + (k % 2) * 22)
        cr.curve_to(70, -124, 104, -90, 94, -10); cr.curve_to(84, -50, 60, -72, 20, -78)
        cr.curve_to(-10, -60, -50, -70, -70, -50); cr.curve_to(-80, -40, -88, -30, -94, -10); cr.close_path()
        shaded_fill(cr, color, -94, -130, 94, -20); ink(cr, 4)
        cr.move_to(-40, -114); cr.curve_to(-20, -100, 0, -96, 30, -104); src(cr, light(color, 0.35), 0.6); lw(cr, 3); cr.stroke()
    return front

def hair_bald(color):
    def front(cr, P):
        for side in (-1, 1):
            cr.move_to(side * 92, 4); cr.curve_to(side * 100, -40, side * 90, -70, side * 72, -84); cr.curve_to(side * 80, -50, side * 82, -20, side * 92, 4)
            shaded_fill(cr, color, 0, -84, 0, 4); ink(cr, 3.6)
        cr.move_to(-40, -96); cr.curve_to(-20, -108, 20, -108, 40, -96); src(cr, (1, 1, 1), 0.35); lw(cr, 6); cr.stroke()
    return front

def hair_long(color):
    def back(cr, P):
        cr.move_to(-100, -20); cr.curve_to(-120, -120, -50, -140, 0, -138); cr.curve_to(50, -140, 120, -120, 100, -20)
        cr.curve_to(110, 60, 104, 140, 80, 190); cr.line_to(-80, 190); cr.curve_to(-104, 140, -110, 60, -100, -20); cr.close_path()
        shaded_fill(cr, color, -100, -140, 100, 190); ink(cr, 4)
    def front(cr, P):
        cr.move_to(-94, 10); cr.curve_to(-104, -100, -40, -130, 10, -124); cr.curve_to(70, -120, 104, -80, 94, 10)
        cr.curve_to(84, -50, 50, -80, 10, -86); cr.curve_to(-30, -70, -70, -50, -94, 10); cr.close_path()
        shaded_fill(cr, color, -94, -130, 94, 10); ink(cr, 4)
    return back, front

def hair_gray_bun(color):
    b, f = hair_bun(color)
    def extra(cr, P, expr):
        for side in (-1, 1):
            cr.arc(side * 34, -6, 26, 0, 2 * math.pi); src(cr, (0.85, 0.9, 1), 0.22); cr.fill_preserve(); src(cr, (0.45, 0.32, 0.22)); lw(cr, 4.5); cr.stroke()
        cr.move_to(-8, -6); cr.line_to(8, -6); src(cr, (0.45, 0.32, 0.22)); lw(cr, 4); cr.stroke()
        for side in (-1, 1):
            cr.move_to(side * 60, 0); cr.curve_to(side * 64, 4, side * 68, 10, side * 72, 16); src(cr, dark(P["skin"], 0.3), 0.6); lw(cr, 2); cr.stroke()
    return b, f, extra

def mustache(cr, P, expr):
    cr.move_to(-36, 40); cr.curve_to(-20, 26, -4, 30, 0, 38); cr.curve_to(4, 30, 20, 26, 36, 40); cr.curve_to(20, 50, 6, 46, 0, 42); cr.curve_to(-6, 46, -20, 50, -36, 40)
    cr.close_path(); shaded_fill(cr, P["brow"], 0, 26, 0, 50); ink(cr, 3)

def suit_detail(cr, P, x, y, h):
    cr.move_to(x - 26, y + 6); cr.line_to(x, y + 60); cr.line_to(x + 26, y + 6); cr.close_path(); src(cr, (1, 1, 1)); cr.fill_preserve(); ink(cr, 3)
    cr.move_to(x, y + 22); cr.line_to(x - 12, y + 40); cr.line_to(x, y + 150); cr.line_to(x + 12, y + 40); cr.close_path(); shaded_fill(cr, hx("#B8322A"), x - 12, 0, x + 12, 0); ink(cr, 3)
    for side in (-1, 1):
        cr.move_to(x + side * 28, y + 4); cr.line_to(x + side * 10, y + 80); cr.line_to(x + side * 40, y + 60); cr.close_path(); shaded_fill(cr, dark(P["shirt"], 0.15), x, 0, x + side * 40, 0); ink(cr, 3)
    for k in range(2):
        cr.arc(x + 4, y + 120 + k * 40, 5, 0, 2 * math.pi); src(cr, dark(P["shirt"], 0.5)); cr.fill()

def apron_detail(cr, P, x, y, h):
    cr.move_to(x - 58, y + 50); cr.line_to(x + 58, y + 50); cr.line_to(x + 66, y + h); cr.line_to(x - 66, y + h); cr.close_path()
    shaded_fill(cr, hx("#D63B3B"), x - 66, 0, x + 66, 0); ink(cr, 3.4)
    cr.move_to(x - 58, y + 50); cr.curve_to(x - 50, y + 20, x - 40, y + 6, x - 30, y + 2); src(cr, hx("#D63B3B")); lw(cr, 7); cr.stroke()
    cr.move_to(x + 58, y + 50); cr.curve_to(x + 50, y + 20, x + 40, y + 6, x + 30, y + 2); cr.stroke()
    cr.rectangle(x - 30, y + 110, 60, 40); src(cr, (1, 1, 1), 0.85); lw(cr, 3); cr.stroke()

def char(kind):
    if kind == "rosa":
        b, f = hair_bun(hx("#2B1710"))
        return dict(skin=hx("#B5774F"), shirt=hx("#F4F1EA"), sleeve=hx("#F4F1EA"), pants=hx("#3D4F7A"), shoes=hx("#5A3A2A"), iris=hx("#5A3A22"), brow=hx("#2B1710"), lashes=True, hair_back=b, hair_front=f, shoulder=88, waist=70, bseed=0.4)
    if kind == "rosa_avental":
        P = char("rosa"); P["top_detail"] = apron_detail; return P
    if kind == "chefe":
        return dict(skin=hx("#EFC5A0"), shirt=hx("#4F5B6E"), sleeve=hx("#4F5B6E"), pants=hx("#3A4252"), shoes=hx("#1E1E22"), iris=hx("#4A6A8A"), brow=hx("#6E6E6E"), hair_front=hair_bald(hx("#8A8A8A")), extra=mustache, top_detail=suit_detail, shoulder=104, waist=92, bseed=1.3)
    if kind == "lucas":
        return dict(skin=hx("#C68A5E"), shirt=hx("#6C7A89"), sleeve=hx("#6C7A89"), pants=hx("#2C3E50"), shoes=hx("#E8E8E8"), iris=hx("#3B2A1E"), brow=hx("#141414"), hair_front=hair_short(hx("#141414"), True), shoulder=90, waist=72, bseed=2.1)
    if kind == "mae":
        b, f = hair_long(hx("#3B2314"))
        return dict(skin=hx("#D9A07A"), shirt=hx("#8E44AD"), sleeve=hx("#8E44AD"), pants=hx("#34495E"), shoes=hx("#2C2C2C"), iris=hx("#4A2E1A"), brow=hx("#3B2314"), lashes=True, hair_back=b, hair_front=f, shoulder=86, waist=70, bseed=0.9)
    if kind == "vovo":
        b, f, e = hair_gray_bun(hx("#DADADA"))
        return dict(skin=hx("#F0CDB2"), shirt=hx("#E67E22"), sleeve=hx("#E67E22"), pants=hx("#5D6D7E"), shoes=hx("#F2F2F2"), iris=hx("#5A7A9A"), brow=hx("#BFBFBF"), lashes=True, hair_back=b, hair_front=f, extra=e, shoulder=84, waist=78, bseed=1.7)
    if kind == "neto":
        return dict(skin=hx("#F1C9A5"), shirt=hx("#D9483B"), sleeve=hx("#D9483B"), pants=hx("#2C3E50"), shoes=hx("#1E1E1E"), iris=hx("#4B8A4B"), brow=hx("#6B3E1E"), hair_front=hair_short(hx("#6B3E1E")), shoulder=84, waist=68, bseed=0.2)
    if kind == "marcos":
        return dict(skin=hx("#8D5A3B"), shirt=hx("#2E9E5B"), sleeve=hx("#2E9E5B"), pants=hx("#2C3E50"), shoes=hx("#3A2A20"), iris=hx("#2B1A10"), brow=hx("#141414"), hair_front=hair_short(hx("#141414")), shoulder=94, waist=76, bseed=2.7)
    if kind == "joana":
        b, f = hair_bun(hx("#1E120C"))
        return dict(skin=hx("#9C6644"), shirt=hx("#1ABC9C"), sleeve=hx("#1ABC9C"), pants=hx("#138D75"), shoes=hx("#2C2C2C"), iris=hx("#3B2416"), brow=hx("#1E120C"), lashes=True, hair_back=b, hair_front=f, shoulder=86, waist=70, bseed=3.1)
    if kind == "joana_exec":
        P = char("joana"); P.update(shirt=hx("#2C3E66"), sleeve=hx("#2C3E66"), pants=hx("#1F2A44"), shoes=hx("#7A1F2B"), top_detail=blazer_detail); return P
    raise KeyError(kind)

def blazer_detail(cr, P, x, y, h):
    cr.move_to(x - 24, y + 6); cr.line_to(x, y + 70); cr.line_to(x + 24, y + 6); cr.close_path(); src(cr, (1, 1, 1)); cr.fill_preserve(); ink(cr, 3)
    for side in (-1, 1):
        cr.move_to(x + side * 26, y + 4); cr.line_to(x + side * 6, y + 90); cr.line_to(x + side * 44, y + 70); cr.close_path(); shaded_fill(cr, dark(P["shirt"], 0.15), x, 0, x + side * 44, 0); ink(cr, 3)
    cr.arc(x - 50, y + 60, 9, 0, 2 * math.pi); src(cr, hx("#F1C40F")); cr.fill_preserve(); ink(cr, 2)
