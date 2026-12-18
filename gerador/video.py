import math, os, random, subprocess, sys, wave
import numpy as np
import cairocffi as cairo
import rig, cena, cena2
from rig import hx, src, lw, ink, shaded_fill, ellipse, char, person, OUT
from cena import W, H, rr, box, glow, label, speech
from cena2 import *

FPS = 30
BASE = "/home/claude/v3/out"
DOWN = (0.2, 0.12); WAVE = (2.7, 0.3); UP = (2.5, 0.25); HOLD = (0.15, -0.95); PHONE = (0.45, 2.3); POINT = (1.45, 0.05); HIP = (0.6, -1.7)

def pop(x):
    x = max(0, min(1, x)); c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def ease(x):
    x = max(0, min(1, x)); return x * x * (3 - 2 * x)

def confetti(cr, t, seed=5, n=80):
    rnd = random.Random(seed)
    for k in range(n):
        px = rnd.uniform(0, W); sp = rnd.uniform(0.6, 1.2); off = rnd.uniform(0, 400)
        col = hx(rnd.choice(["#E74C3C", "#F1C40F", "#2ECC71", "#3498DB", "#9B59B6", "#FF7AB6"]))
        py = -60 + (t * 380 * sp + off) % (H + 100)
        cr.save(); cr.translate(px + 30 * math.sin(t * 3 + k), py); cr.rotate(t * 5 * sp + k)
        rr(cr, -13, -6, 26, 12, 3); src(cr, col); cr.fill(); cr.restore()

def stamp(cr, s, x, y, t0, t, col, size=70, rot=-0.12):
    p = pop((t - t0) / 0.35)
    if p <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(p, p)
    cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    w = cr.text_extents(s)[4]
    rr(cr, -w / 2 - 28, -size * 0.98, w + 56, size * 1.34, 18); src(cr, (1, 1, 1), 0.95); cr.fill()
    rr(cr, -w / 2 - 28, -size * 0.98, w + 56, size * 1.34, 18); src(cr, hx(col)); lw(cr, 9); cr.stroke()
    cr.move_to(-w / 2, 0); src(cr, hx(col)); cr.show_text(s)
    cr.restore()

def badge(cr, s, x, y, t0, t, bg="#F5C518", fg="#5A3E00", r=96):
    p = pop((t - t0) / 0.4)
    if p <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(p, p)
    cr.arc(0, 0, r, 0, 2 * math.pi); shaded_fill(cr, hx(bg), -r, -r, r, r, 0.25); ink(cr, 6)
    cr.restore()
    label(cr, s, x, y + r * 0.32 * p, r * 0.85 * p, hx(fg))

def bubble_icon(cr, x, y, t0, t, draw, r=70):
    p = pop((t - t0) / 0.35)
    if p <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(p, p)
    cr.arc(0, 0, r, 0, 2 * math.pi); src(cr, (1, 1, 1)); cr.fill_preserve(); ink(cr, 5)
    draw(cr); cr.restore()

def bulb(cr):
    for k in range(8):
        a = k * math.pi / 4
        cr.move_to(math.cos(a) * 44, math.sin(a) * 44 - 6); cr.line_to(math.cos(a) * 58, math.sin(a) * 58 - 6); src(cr, hx("#F5B700")); lw(cr, 6); cr.stroke()
    cr.arc(0, -10, 30, 0, 2 * math.pi); shaded_fill(cr, hx("#FFE066"), -30, -40, 30, 20); ink(cr, 4)
    rr(cr, -14, 18, 28, 16, 4); src(cr, hx("#9AA3AD")); cr.fill_preserve(); ink(cr, 3)

def heart(cr):
    cr.move_to(0, 28); cr.curve_to(-50, -6, -30, -50, 0, -22); cr.curve_to(30, -50, 50, -6, 0, 28); src(cr, hx("#E74C3C")); cr.fill_preserve(); ink(cr, 3)

def qmark(cr):
    label(cr, "?", 0, 30, 90, hx("#2B1B14"))

def excl(cr):
    label(cr, "!!", 0, 30, 84, hx("#C0392B"))

def rock(cr):
    cr.move_to(-36, 20); cr.curve_to(-46, -24, 0, -42, 36, -16); cr.curve_to(52, 10, 30, 34, -6, 32); cr.close_path(); shaded_fill(cr, hx("#9A9A9A"), -40, -40, 40, 30); ink(cr, 4)

def conta(cr, x, y, s, t, pago_t):
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(-0.06)
    rr(cr, -120, -150, 240, 300, 12); src(cr, (1, 1, 1)); cr.fill_preserve(); ink(cr, 5)
    cr.arc(-66, -96, 28, 0, 2 * math.pi); src(cr, hx("#F5C518")); cr.fill()
    cr.move_to(-70, -118); cr.line_to(-80, -94); cr.line_to(-62, -94); cr.line_to(-72, -72); src(cr, OUT); lw(cr, 4); cr.stroke()
    label(cr, "CONTA DE LUZ", 24, -86, 24, hx("#2B1B14"))
    for k in range(6):
        rr(cr, -90, -40 + k * 30, 180 - (k % 2) * 50, 12, 5); src(cr, hx("#D5D8DC")); cr.fill()
    cr.restore()
    if t > pago_t:
        stamp(cr, "PAGO", x + 10, y + 50, pago_t, t, "#27AE60", 66)

def counter(cr, x, y, value, sub, c="#E74C3C"):
    rr(cr, x - 210, y - 70, 420, 130, 30); shaded_fill(cr, hx("#FFFFFF"), x - 210, y - 70, x + 210, y + 60, 0.1); ink(cr, 5)
    label(cr, value, x, y + 10, 64, hx(c))
    label(cr, sub, x, y + 46, 26, hx("#555555"))

def audio_card(cr, x, y, t, prog, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    speech(cr, 0, 0, 620, 170, (-0.2, 1))
    cr.arc(-226, 0, 44, 0, 2 * math.pi); src(cr, hx("#25D366")); cr.fill()
    cr.move_to(-238, -24); cr.line_to(-238, 24); cr.line_to(-204, 0); cr.close_path(); src(cr, (1, 1, 1)); cr.fill()
    for k in range(16):
        hh = 20 + 50 * abs(math.sin(k * 1.7 + 0.5)); rr(cr, -160 + k * 18, -hh / 2, 10, hh, 5)
        src(cr, hx("#25D366") if k / 16 < prog else hx("#B9C2C9")); cr.fill()
    label(cr, "0:04", 214, 16, 46, hx("#2B1B14"))
    cr.restore()

ROSA, ROSAA, CHEFE = char("rosa"), char("rosa_avental"), char("chefe")
LUCAS, MAE = char("lucas"), char("mae")
VOVO, NETO = char("vovo"), char("neto")
MARCOS = char("marcos")
JOANA, JOANAX = char("joana"), char("joana_exec")
CLI1 = dict(char("neto")); CLI1.update(shirt=hx("#3E8ED0"), sleeve=hx("#3E8ED0"))
CLI2 = dict(char("mae")); CLI2.update(shirt=hx("#F39C12"), sleeve=hx("#F39C12"))
CLI3 = dict(char("marcos")); CLI3.update(shirt=hx("#9B59B6"), sleeve=hx("#9B59B6"))

def m1(cr, t, d, a):
    cena.bg_office(cr, t)
    person(cr, CHEFE, 860, 1150, t, "neutral", sc=0.9, la=DOWN, ra=DOWN)
    type_ = math.sin(t * 16) * 0.12
    person(cr, ROSA, 360, 1150, t, "happy", la=(0.2 + type_, -0.9), ra=(0.2 - type_, -0.9), sc=1.05, look=(1, 1))
    cena.desk(cr, 330, 1440)

def m2(cr, t, d, a):
    cena.bg_office(cr, t)
    lh, rh, hy = person(cr, CHEFE, 820, 1150, t, "smirk", sc=1.0, la=DOWN, ra=PHONE)
    cena.phone(cr, rh[0] - 6, rh[1] - 50, 0.15, 1.3, audio=t)
    person(cr, ROSA, 320, 1150, t, "neutral", sc=1.0, la=DOWN, ra=(0.2, -0.9), look=(1, 0))
    cena.desk(cr, 300, 1440)
    audio_card(cr, 540, 520, t, min(1, t / max(0.5, d - 0.5)), pop(t / 0.5))

def m3(cr, t, d, a):
    cena.bg_office(cr, t)
    shake = math.sin(t * 40) * 4 * max(0, 1 - t)
    lh, rh, hy = person(cr, ROSA, 540 + shake, 1150, t, "shock", sc=1.12, la=(0.5, 0.4), ra=PHONE, look=(1, 0))
    cena.phone(cr, rh[0] - 6, rh[1] - 50, 0.2, 1.4, audio=t)
    cena.desk(cr, 540, 1460, 700)
    for k in range(5):
        p = min(1, t / 1.6)
        px = 540 + (k - 2) * 60 + p * (k - 2) * 240; py = 1430 - p * 520 + p * p * 520
        cr.save(); cr.translate(px, py); cr.rotate(p * 6 * (1 if k % 2 else -1)); rr(cr, -46, -58, 92, 116, 4); src(cr, (1, 1, 1)); cr.fill_preserve(); ink(cr, 3); cr.restore()
    speech(cr, 540, 420, 820, 200, (0.3, 1), pop(t / 0.4))
    if t > 0.1:
        label(cr, "\u201cRosa, a gente não", 540, 404, 50, hx("#2B1B14"), a=min(1, t * 3))
        label(cr, "precisa mais de você.\u201d", 540, 464, 50, hx("#2B1B14"), a=min(1, t * 3))

def m4(cr, t, d, a):
    cena.bg_kitchen(cr, t, True)
    person(cr, ROSA, 540, 1080, t, "sad", sc=1.05, la=(0.15, -0.95), ra=(0.15, -0.95), tilt=0.06, look=(0, 1))
    cena.table(cr, 540, 1440, 780)
    for k in range(3):
        rr(cr, 230 + k * 14, 1392 - k * 8, 170, 76, 8); src(cr, hx("#7BC67B")); cr.fill_preserve(); ink(cr, 3)
    label(cr, "R$ 50", 330, 1404, 38, hx("#1F4D1F"))
    box(cr, 650, 1360, 230, 84, hx("#F7E7C6"), 6, 0.15)
    label(cr, "Receita da mãe", 765, 1410, 26, hx("#6B3B1E"))
    if t > 1.2:
        for k in range(3):
            cr.arc(360 + k * 22, 1380 - (t * 40 + k * 20) % 60, 6, 0, 2 * math.pi)

def m5(cr, t, d, a):
    cena.bg_kitchen(cr, t, False)
    lh, rh, hy = person(cr, ROSAA, 540, 1080, t, "happy", sc=1.05, la=WAVE if t > 0.6 else DOWN, ra=HOLD)
    bubble_icon(cr, 760, 700, 0.4, t, bulb)
    cena.table(cr, 540, 1440, 780)
    n = min(10, int(t * 4))
    for k in range(n):
        cena.marmita(cr, 280 + (k % 5) * 120, 1420 - (k // 5) * 54, 0.95)

def m6(cr, t, d, a):
    cena.bg_street(cr, t)
    person(cr, ROSAA, 430, 1020, t, "laugh", sc=1.0, la=WAVE, ra=(1.2, 0.5))
    cena.stall(cr, 430, 1400, 8)
    for i, P in enumerate((CLI1, CLI2, CLI3)):
        arr = 0.3 + i * 0.7
        if t < arr: continue
        p = ease((t - arr) / 0.9)
        x = 1300 + (800 + i * 110 - 1300) * p
        person(cr, P, x, 1100 - i * 8, t + i, "happy", sc=0.78, walk=t * 1.4 if p < 1 else 0)
        if p >= 1: bubble_icon(cr, x, 760 - i * 8, arr + 0.9, t, heart, 46)
    if t > 1.6:
        counter(cr, 760, 360, f"{min(100, int((t - 1.6) * 60))} por dia", "marmitas vendidas")

def m7(cr, t, d, a):
    cena.bg_street(cr, t)
    person(cr, ROSAA, 430, 1020, t, "neutral" if t < 1.6 else "smirk", sc=1.0, la=DOWN, ra=HIP)
    cena.stall(cr, 430, 1400, 6)
    p = ease(t / 1.8)
    x = 1350 + (860 - 1350) * p
    person(cr, CHEFE, x, 1080, t, "sheepish", sc=0.92, la=DOWN, ra=(2.6, 1.5) if p >= 1 else DOWN, walk=t * 1.3 if p < 1 else 0, look=(-1, 0))
    if p >= 1: bubble_icon(cr, x, 730, 1.9, t, qmark, 56)

def m8(cr, t, d, a):
    cena.bg_street(cr, t)
    lh, rh, hy = person(cr, ROSAA, 430, 1020, t, "happy", sc=1.0, la=DOWN, ra=POINT if t > 0.5 else HOLD)
    cena.stall(cr, 430, 1400, 5)
    person(cr, CHEFE, 840, 1080, t, "shock" if t > 2.2 else "neutral", sc=0.92, la=(1.3, 0.2), ra=DOWN, look=(-1, 0))
    g = ease((t - 0.5) / 0.8)
    mx = rh[0] + (700 - rh[0]) * g; my = rh[1] - 20
    cena.marmita(cr, mx, my, 1.05, closed=True)
    if t > 1.2: stamp(cr, "-10%", 560, 560, 1.2, t, "#E74C3C", 64)
    if t > 2.2: bubble_icon(cr, 900, 720, 2.2, t, qmark, 56)

def m9(cr, t, d, a):
    cena.bg_street(cr, t)
    person(cr, ROSAA, 430, 1020 - abs(math.sin(t * 6)) * 10, t, "laugh", sc=1.0, la=UP, ra=UP, talk=a(t))
    cena.stall(cr, 430, 1400, 5)
    person(cr, CHEFE, 850, 1080, t, "sheepish", sc=0.92, la=DOWN, ra=(2.6, 1.5), look=(-1, 0))
    speech(cr, 540, 420, 860, 200, (-0.4, 1), pop(t / 0.4))
    label(cr, "\u201cSe não fosse aquele áudio,", 540, 404, 46, hx("#2B1B14"), a=min(1, t * 3))
    label(cr, "eu não estaria aqui.\u201d", 540, 462, 46, hx("#2B1B14"), a=min(1, t * 3))
    if t > d - 2.2: confetti(cr, t - (d - 2.2), 3)

def v1(cr, t, d, a):
    bg_bedroom(cr, t)
    wig = math.sin(t * 14) * 0.15
    person(cr, LUCAS, 540, 1100, t, "happy", sc=1.05, la=(0.2 + wig, -0.95), ra=(0.2 - wig, -0.95), look=(0, -1))
    gamer_desk(cr, 540, 1440, t)
    console(cr, 540, 1340 + 8 * math.sin(t * 14), 0.05 * math.sin(t * 14), 0.9)
    clock(cr, 900, 640, t, 10)

def v2(cr, t, d, a):
    bg_bedroom(cr, t)
    p = ease(t / 1.2)
    mx = 1300 + (800 - 1300) * p
    angry = t > 1.0
    lh, rh, hy = person(cr, MAE, mx, 1100, t, "angry" if angry else "neutral", sc=1.0, la=DOWN, ra=(2.4, 0.6) if 1.4 < t < 2.2 else DOWN, walk=t * 1.4 if p < 1 else 0, talk=a(t) if angry else 0)
    person(cr, LUCAS, 330, 1100, t, "shock" if t > 1.6 else "happy", sc=1.0, la=(0.2, -0.95), ra=(0.2, -0.95))
    gamer_desk(cr, 330, 1440, t, on=t < 2.2)
    trash(cr, 940, 1660)
    if t < 1.4:
        console(cr, 330, 1340, 0, 0.85)
    else:
        q = ease((t - 1.4) / 0.9)
        cx = 330 + (940 - 330) * q; cy = 1340 - 360 * math.sin(q * math.pi) + 120 * q
        if q < 1: console(cr, cx, cy, q * 9, 0.85)

def v3(cr, t, d, a):
    bg_bedroom(cr, t, 0.35)
    person(cr, MAE, 780, 1100, t, "angry", sc=1.0, la=DOWN, ra=POINT, talk=a(t), look=(-1, 0))
    person(cr, LUCAS, 320, 1100, t, "sad", sc=1.0, la=DOWN, ra=DOWN, tilt=0.06, look=(1, 1))
    trash(cr, 560, 1680)
    speech(cr, 640, 450, 760, 190, (0.25, 1), pop(t / 0.4))
    label(cr, "\u201cIsso não vai te levar", 640, 436, 46, hx("#2B1B14"), a=min(1, t * 3))
    label(cr, "a lugar nenhum!\u201d", 640, 492, 46, hx("#2B1B14"), a=min(1, t * 3))

def v4(cr, t, d, a):
    bg_bedroom(cr, t, 0.55)
    trash(cr, 800, 1680)
    lh, rh, hy = person(cr, LUCAS, 440, 1100, t, "happy" if t > 1.5 else "neutral", sc=1.05, la=DOWN, ra=(0.5, 1.6))
    q = ease((t - 0.3) / 1.0)
    cx, cy = 800 + (rh[0] + 20 - 800) * q, 1500 + (rh[1] - 1500) * q
    console(cr, cx, cy, 0, 0.95)
    glow(cr, cx, cy, 300, (1, 0.95, 0.7), 0.35)
    if t > 1.5:
        for k in range(8):
            an = k * math.pi / 4 + t * 2; r_ = 130 + 18 * math.sin(t * 6 + k)
            cr.arc(cx + math.cos(an) * r_, cy + math.sin(an) * r_, 8, 0, 2 * math.pi); src(cr, hx("#FFF2A8")); cr.fill()
        cr.save(); cr.translate(cx + 120, cy - 140); cr.rotate(math.sin(t * 10) * 0.6)
        rr(cr, -10, -60, 20, 100, 8); shaded_fill(cr, hx("#BDC3C7"), -10, 0, 10, 0); ink(cr, 3)
        cr.arc(0, -70, 28, 0, 2 * math.pi); shaded_fill(cr, hx("#BDC3C7"), -28, -98, 28, -42); ink(cr, 3)
        cr.arc(0, -82, 12, 0, 2 * math.pi); src(cr, hx("#2E2450")); cr.fill()
        cr.restore()

def v5(cr, t, d, a):
    bg_bedroom(cr, t)
    person(cr, LUCAS, 440, 1100, t, "talk", sc=1.0, la=(0.2, -0.95), ra=(0.45, 2.0), talk=0.3 + 0.3 * abs(math.sin(t * 9)))
    gamer_desk(cr, 540, 1440, t)
    rr(cr, 700, 1280, 30, 140, 8); src(cr, hx("#333333")); cr.fill(); cr.arc(715, 1270, 34, 0, 2 * math.pi); shaded_fill(cr, hx("#555555"), 681, 1236, 749, 1304); ink(cr, 3)
    for k, v in enumerate(("1", "10", "100", "1.000", "10.000", "100.000")):
        if t > 0.4 + k * 0.45:
            pass
    vals = ["1", "10", "100", "1.000", "10.000", "100.000"]
    i = min(len(vals) - 1, int(max(0, t - 0.3) / 0.5))
    counter(cr, 700, 640, vals[i], "visualizações", "#E74C3C")
    for k in range(i + 1):
        bubble_icon(cr, 180 + (k * 157) % 760, 380 + (k % 2) * 90, 0.3 + k * 0.5, t, heart, 40)

def v6(cr, t, d, a):
    bg_bedroom(cr, t)
    person(cr, LUCAS, 540, 1100 - abs(math.sin(t * 6)) * 12, t, "laugh", sc=1.05, la=UP, ra=UP)
    badge(cr, "1M", 540, 640, 0.3, t, "#F5C518", "#5A3E00", 130)
    label(cr, "inscritos", 540, 820, 48, hx("#FFFFFF"), a=min(1, max(0, t - 0.6) * 3), shadow=True)
    if t > 0.6: confetti(cr, t - 0.6, 12, 60)

def v7(cr, t, d, a):
    bg_bedroom(cr, t)
    lh, rh, hy = person(cr, LUCAS, 330, 1100, t, "smirk", sc=1.0, la=DOWN, ra=POINT)
    sh = t > 2.0
    person(cr, MAE, 780, 1100, t, "shock" if 2.0 < t < 3.2 else ("laugh" if t >= 3.2 else "neutral"), sc=1.0, la=(1.3, 0.2) if sh else DOWN, ra=DOWN, look=(-1, 0))
    q = ease((t - 0.4) / 1.0)
    conta(cr, rh[0] + 60 + 120 * q, rh[1] - 120, 0.75 + 0.15 * q, t, 1.8)

def v8(cr, t, d, a):
    bg_bedroom(cr, t)
    gamer_desk(cr, 540, 1440, t)
    wig = math.sin(t * 14) * 0.15
    person(cr, MAE, 700, 1100, t, "laugh", sc=1.0, la=(0.2 + wig, -0.95), ra=(0.2 - wig, -0.95), look=(0, -1))
    console(cr, 700, 1340 + 8 * math.sin(t * 14), 0.05 * math.sin(t * 14), 0.85)
    person(cr, LUCAS, 300, 1100, t, "laugh", sc=0.95, la=HIP, ra=HIP)
    if t > d - 2.2: confetti(cr, t - (d - 2.2), 7)

def n1(cr, t, d, a):
    bg_pool(cr, t)
    person(cr, VOVO, 540, 640, t, "sad" if t < 1.5 else "neutral", sc=0.92, la=HOLD, ra=HOLD, look=(0, 1))

def n2(cr, t, d, a):
    bg_pool(cr, t)
    person(cr, VOVO, 330, 640, t, "neutral" if t < 1.2 else "angry", sc=0.9, la=DOWN, ra=DOWN, look=(1, 0))
    person(cr, NETO, 780, 660, t, "laugh", sc=0.88, la=DOWN, ra=POINT, talk=a(t), bob=abs(math.sin(t * 8)) * 8)
    bubble_icon(cr, 780, 330, 0.5, t, rock, 70)

def n3(cr, t, d, a):
    bg_pool(cr, t)
    lh, rh, hy = person(cr, VOVO, 540, 640, t, "smirk", sc=0.92, la=DOWN, ra=(0.5, 1.6))
    if t > 0.6:
        cr.save(); cr.translate(rh[0] + 20, rh[1] - 20)
        cr.arc(0, 0, 40, math.pi, 2 * math.pi); cr.close_path(); shaded_fill(cr, hx("#2E86C1"), -40, -40, 40, 0); ink(cr, 4)
        cr.restore()
    calendar(cr, 120, 260, min(4, int(t * 2) + 1), t)

def n4(cr, t, d, a):
    bg_pool(cr, t)
    swimmer(cr, VOVO, 540 + 30 * math.sin(t * 1.2), 1320 + 10 * math.sin(t * 2), t, "shock" if t < 1.5 else "sheepish", speed=0.6, floaties=True)

def n5(cr, t, d, a):
    bg_pool(cr, t)
    ph = (t / 2.6) % 1
    x = 170 + 740 * (0.5 - 0.5 * math.cos(ph * 2 * math.pi))
    swimmer(cr, VOVO, x, 1460, t, "smirk", speed=1.6)
    calendar(cr, 120, 260, min(8, int(t * 3) + 1), t)
    if int(t * 0.8) % 2 == 1:
        for k in range(40):
            rx = (k * 97 + t * 300) % W; ry = (k * 173 + t * 900) % 1040
            cr.move_to(rx, ry); cr.line_to(rx - 8, ry + 30); src(cr, hx("#9FD3F0"), 0.7); lw(cr, 3); cr.stroke()

def n6(cr, t, d, a):
    bg_pool(cr, t)
    person(cr, VOVO, 330, 640, t, "smirk", sc=0.9, la=DOWN, ra=POINT, talk=a(t))
    person(cr, NETO, 780, 660, t, "shock" if t > 1 else "laugh", sc=0.88, la=DOWN, ra=DOWN, look=(-1, 0))
    if t > 0.5: badge(cr, "VS", 555, 380, 0.5, t, "#E74C3C", "#FFFFFF", 80)

def n7(cr, t, d, a):
    bg_pool(cr, t)
    cr.rectangle(990, 1040, 24, H - 1040); src(cr, hx("#F5C518"), 0.9); cr.fill()
    pv = ease(t / max(1.5, d - 1.2)); pn = ease(t / max(1.8, d - 0.2)) * 0.82
    swimmer(cr, NETO, 130 + 790 * pn, 1760, t, "shock", cap="#C0392B", speed=1.8)
    xv = 130 + 790 * pv
    swimmer(cr, VOVO, xv, 1460, t, "laugh" if pv >= 0.99 else "smirk", speed=2.1)
    if pv >= 0.99: badge(cr, "1º", xv, 1170, t - 0.01 - (t - d + 1.2) if False else d - 1.2, t, "#F5C518", "#5A3E00", 90)

def n8(cr, t, d, a):
    bg_pool(cr, t)
    lh, rh, hy = person(cr, VOVO, 330, 640, t, "laugh", sc=0.9, la=UP, ra=UP)
    medal(cr, 330, 760)
    swimmer(cr, NETO, 720, 1340 + 10 * math.sin(t * 2), t, "sheepish", cap="#C0392B", speed=0.6, floaties=True)
    if t > d - 2.2: confetti(cr, t - (d - 2.2), 9)

EXAM = CHEFE

def a1(cr, t, d, a):
    cena.bg_street(cr, t)
    car(cr, 540, 1560, t, driver=MARCOS, dexpr="sheepish", passenger=EXAM, pexpr="angry", bounce=5)
    for k in range(7):
        t0 = 0.3 + k * 0.42
        if t > t0: stamp(cr, "REPROVADO", 540 + ((k % 3) - 1) * 170, 420 + k * 72, t0, t, "#C0392B", 54, -0.2 + (k % 3) * 0.14)
    if t > 3.4: badge(cr, "7x", 900, 300, 3.4, t, "#C0392B", "#FFFFFF", 90)

def a2(cr, t, d, a):
    cena.bg_street(cr, t)
    car(cr, 480, 1560, t, driver=MARCOS, dexpr="shock" if t > 0.8 else "sheepish", passenger=EXAM if t < 0.8 else None, pexpr="shock", bounce=14)
    if t > 0.8:
        p = ease((t - 0.8) / 2.6)
        person(cr, EXAM, 520 + 640 * p, 1180, t, "shock", sc=0.85, la=UP, ra=UP, walk=t * 2.2, bob=abs(math.sin(t * 12)) * 16)

def a3(cr, t, d, a):
    cena.bg_street(cr, t)
    person(cr, MARCOS, 330, 1100, t, "sad", sc=0.95, la=DOWN, ra=DOWN, tilt=0.06, look=(0, 1))
    person(cr, CLI1, 720, 1120, t, "laugh", sc=0.85, la=DOWN, ra=POINT, talk=a(t))
    person(cr, CLI3, 920, 1130, t + 1, "laugh", sc=0.82, la=HIP, ra=HIP)
    speech(cr, 700, 460, 640, 170, (0.1, 1), pop(t / 0.4))
    label(cr, "\u201cDesiste, vai de ônibus!\u201d", 700, 474, 44, hx("#2B1B14"), a=min(1, t * 3))

def a4(cr, t, d, a):
    cena.bg_street(cr, t)
    for k, cx in enumerate((160, 420, 680, 940)):
        cone(cr, cx, 1840, 0.9)
    x = 540 + 230 * math.sin(t * 1.3)
    car(cr, x, 1560, t, driver=MARCOS, dexpr="smirk", bounce=3)
    clock(cr, 900, 330, t, 12)
    calendar(cr, 90, 260, min(4, int(t * 2) + 1), t)

def a5(cr, t, d, a):
    cena.bg_street(cr, t)
    shake = math.sin(t * 30) * 3
    car(cr, 540, 1560, t, driver=MARCOS, dexpr="neutral", passenger=EXAM, pexpr="shock", bounce=0)
    badge(cr, "8ª", 270, 330, 0.3, t, "#F5C518", "#5A3E00", 100)
    for k in range(3):
        cr.move_to(360 + k * 26 + shake, 1260); cr.line_to(352 + k * 26 + shake, 1290); src(cr, hx("#7FD3F7")); lw(cr, 5); cr.stroke()

def a6(cr, t, d, a):
    cena.bg_street(cr, t)
    car(cr, 380, 1560, t, driver=None, passenger=None)
    jump = abs(math.sin(max(0, t - 0.6) * 7)) * 50 if t > 0.6 else 0
    person(cr, MARCOS, 620, 1180 - jump, t, "laugh", sc=0.85, la=UP, ra=UP)
    person(cr, EXAM, 900, 1180, t, "happy", sc=0.85, la=DOWN, ra=(2.3, 0.6))
    if t > 0.4: stamp(cr, "APROVADO", 560, 620, 0.4, t, "#27AE60", 80, -0.08)
    if t > 0.8: confetti(cr, t - 0.8, 31, 50)

def a7(cr, t, d, a):
    cena.bg_street(cr, t)
    car(cr, 420, 1560, t, driver=EXAM, dexpr="shock", bounce=7)
    lh, rh, hy = person(cr, MARCOS, 880, 1180, t, "smirk", sc=0.85, la=HIP, ra=POINT, look=(-1, 0))
    rr(cr, 760, hy - 210, 240, 64, 18); shaded_fill(cr, hx("#2C3E50"), 760, 0, 1000, 0); ink(cr, 4)
    label(cr, "INSTRUTOR", 880, hy - 166, 34, (1, 1, 1))
    bubble_icon(cr, 260, 1150, 1.0, t, excl, 56)
    if t > d - 2.2: confetti(cr, t - (d - 2.2), 21, 50)

def f1(cr, t, d, a):
    cena.bg_office(cr, t, night=True)
    sw = math.sin(t * 3)
    lh, rh, hy = person(cr, JOANA, 470, 1150, t, "neutral", sc=1.0, la=(0.5, -1.3), ra=(0.4, -0.6))
    mop(cr, 470 + 120 + 40 * sw, 1660, 0.3 + 0.15 * sw)
    bucket(cr, 820, 1700)
    for k in range(4):
        ellipse(cr, 300 + k * 140 + 30 * sw, 1700, 70, 14); src(cr, hx("#BFE8FA"), 0.3); cr.fill()
    clock(cr, 900, 640, t, 1)

def f2(cr, t, d, a):
    cena.bg_office(cr, t, night=True)
    person(cr, JOANA, 540, 1150, t, "happy", sc=1.02, la=(0.15, -0.95), ra=(0.15, -0.95), look=(0, 1))
    cena.desk(cr, 540, 1440, 680, monitor=False, lamp=True, papers=False)
    book(cr, 540, 1430, 1.2)
    mop(cr, 900, 1720, -0.2)

def f3(cr, t, d, a):
    cena.bg_office(cr, t, night=True)
    person(cr, JOANA, 380, 1150, t, "sheepish" if t > 1 else "happy", sc=1.0, la=(0.15, -0.95), ra=(0.15, -0.95))
    cena.desk(cr, 380, 1440, 560, monitor=False, lamp=True, papers=False)
    book(cr, 380, 1430, 1.1, "#C0392B")
    p = ease(t / 1.2)
    person(cr, CHEFE, 1300 + (850 - 1300) * p, 1150, t, "shock" if t > 1 else "neutral", sc=0.95, la=DOWN, ra=DOWN, walk=t * 1.3 if p < 1 else 0, look=(-1, 0))
    if t > 1.2: bubble_icon(cr, 850, 760, 1.2, t, excl, 56)

def f4(cr, t, d, a):
    cena.bg_office(cr, t, night=True)
    lh, rh, hy = person(cr, JOANA, 360, 1150, t, "happy", sc=1.0, la=DOWN, ra=POINT)
    lh2, rh2, hy2 = person(cr, CHEFE, 760, 1150, t, "happy", sc=0.95, la=POINT, ra=DOWN, look=(-1, 0))
    q = ease((t - 0.6) / 1.0)
    book(cr, lh2[0] + (rh[0] + 80 - lh2[0]) * q, lh2[1] - 10, 0.8, "#27AE60")
    if t > 2.2:
        for k in range(min(4, int((t - 2.2) * 3) + 1)):
            book(cr, 540 + (k - 1.5) * 40, 1700 - k * 22, 0.7, ["#C0392B", "#2E86C1", "#8E44AD", "#F39C12"][k])

def f5(cr, t, d, a):
    cena.bg_office(cr, t)
    lh, rh, hy = person(cr, JOANA, 540, 1150 - abs(math.sin(t * 5)) * 12, t, "laugh", sc=1.05, la=UP, ra=UP)
    diploma(cr, rh[0], rh[1] - 30, -0.3, 1.1)
    grad_cap(cr, 540, hy - 160)
    if t > 0.5: confetti(cr, t - 0.5, 41, 60)
    calendar(cr, 120, 260, 4, t)
    label(cr, "4 anos", 360, 560, 42, hx("#2B1B14"))

def f6(cr, t, d, a):
    cena.bg_office(cr, t)
    p = ease(t / 1.6)
    person(cr, CLI2, 180, 1200, t, "happy", sc=0.8, la=(0.4 + 0.3 * math.sin(t * 13), -1.4), ra=(0.4 - 0.3 * math.sin(t * 13), -1.4))
    person(cr, CLI1, 920, 1200, t + 1, "happy", sc=0.8, la=(0.4 + 0.3 * math.sin(t * 12), -1.4), ra=(0.4 - 0.3 * math.sin(t * 12), -1.4))
    person(cr, JOANAX, 1300 + (560 - 1300) * p, 1150, t, "happy", sc=1.0, la=DOWN, ra=DOWN, walk=t * 1.3 if p < 1 else 0)

def f7(cr, t, d, a):
    cena.bg_office(cr, t)
    lh, rh, hy = person(cr, JOANAX, 540, 1150, t, "happy" if t < 2 else "laugh", sc=1.05, la=DOWN, ra=POINT)
    cena.desk(cr, 540, 1440, 680, monitor=False, papers=False)
    box(cr, 380, 1370, 320, 70, hx("#2C3E50"), 10, 0.2)
    label(cr, "DIRETORA", 540, 1420, 44, hx("#F5C518"))
    book(cr, rh[0] + 60, rh[1] - 10, 0.75, "#27AE60")
    mop(cr, 960, 1720, -0.15)
    if t > d - 2.2: confetti(cr, t - (d - 2.2), 51, 50)

STORIES = {
    "marmita": [
        ("Durante doze anos, a Rosa trabalhou na mesma empresa, sem faltar um único dia.", m1),
        ("Até que, numa sexta-feira, chegou um áudio do chefe. Quatro segundos.", m2),
        ("Rosa, a gente não precisa mais de você.", m3),
        ("Em casa, ela fez as contas: cinquenta reais, e a receita de frango da mãe dela.", m4),
        ("Na manhã seguinte, fez dez marmitas e saiu pra vender na rua.", m5),
        ("Vendeu tudo em uma hora. No mês seguinte, eram cem marmitas por dia.", m6),
        ("Até que um cliente de terno entrou na fila. Era o ex-chefe.", m7),
        ("Ela serviu a melhor marmita, e ainda deu desconto. Ele perguntou por quê.", m8),
        ("Ela sorriu: se não fosse aquele áudio, eu não estaria aqui.", m9),
    ],
    "videogame": [
        ("O Lucas passava as noites inteiras jogando videogame.", v1),
        ("Um dia, a mãe dele perdeu a paciência, e jogou o videogame no lixo.", v2),
        ("Isso não vai te levar a lugar nenhum, ela disse.", v3),
        ("De madrugada, ele tirou o videogame do lixo, e consertou com as próprias mãos.", v4),
        ("Começou a gravar as partidas e postar na internet, todo santo dia.", v5),
        ("Um ano depois, o canal dele tinha um milhão de inscritos.", v6),
        ("No fim do mês, ele entregou um papel pra mãe: a conta de luz, paga por ele.", v7),
        ("Hoje, quem pede pra jogar, é ela.", v8),
    ],
    "vovo": [
        ("A dona Cida tinha setenta anos, e nunca tinha entrado numa piscina.", n1),
        ("O neto dela riu: vó, você vai afundar igual pedra!", n2),
        ("Ela não respondeu. No dia seguinte, se matriculou na aula de natação.", n3),
        ("Na primeira semana, só conseguia boiar, agarrada na boia.", n4),
        ("Mas ela voltou todos os dias, com chuva ou com sol.", n5),
        ("Seis meses depois, desafiou o neto pra uma corrida.", n6),
        ("E ganhou com folga.", n7),
        ("Hoje, quem está aprendendo a nadar, é o neto. Com a avó.", n8),
    ],
    "autoescola": [
        ("O Marcos reprovou na prova de direção. Uma, duas, sete vezes.", a1),
        ("Numa delas, o examinador desceu do carro no meio da prova.", a2),
        ("Todo mundo dizia: desiste, vai de ônibus.", a3),
        ("Ele não desistiu. Treinou todos os dias, numa rua vazia, desviando de cones.", a4),
        ("Na oitava tentativa, o mesmo examinador entrou no carro. Tremendo.", a5),
        ("E dessa vez: aprovado!", a6),
        ("Hoje, o Marcos é instrutor de autoescola. E adivinha quem é o aluno novo dele?", a7),
    ],
    "faxineira": [
        ("Todas as noites, às dez horas, a Joana limpava o escritório de uma grande empresa.", f1),
        ("Nos intervalos, ela lia escondida os livros esquecidos nas mesas.", f2),
        ("Um dia, o diretor pegou ela lendo um livro de administração.", f3),
        ("Em vez de brigar, ele deixou o livro com ela. E trouxe outro na semana seguinte.", f4),
        ("Ela estudou à noite durante quatro anos, e se formou.", f5),
        ("Anos depois, ela voltou ao mesmo prédio.", f6),
        ("Hoje, ela é a diretora. E todo funcionário novo ganha um livro dela.", f7),
    ],
}

_K = None
def tts(text, path):
    global _K
    import soundfile as sf
    if os.path.exists(path) and os.path.exists(path + ".txt") and open(path + ".txt").read() == text:
        s, sr = sf.read(path, dtype="float32"); return s, sr
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro("/home/claude/tts/kokoro.onnx", "/home/claude/tts/voices.bin")
    s, sr = _K.create(text, voice="pf_dora", speed=1.0, lang="pt-br")
    import soundfile as sf
    sf.write(path, s, sr); open(path + ".txt", "w").write(text)
    return s, sr

def envelope(s, sr):
    hop = sr // FPS
    n = len(s) // hop + 1
    e = np.array([np.sqrt(np.mean(s[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(s) else 0 for i in range(n)])
    m = e.max() if e.max() > 0 else 1
    return np.clip(e / m * 1.4, 0, 1)

def wrap_words(cr, words, size, maxw):
    cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    sp = cr.text_extents(" ")[4]
    lines, cur, cw = [], [], 0
    for i, w in enumerate(words):
        ww = cr.text_extents(w)[4]
        if cur and cw + sp + ww > maxw:
            lines.append((cur, cw)); cur, cw = [], 0
        cw += (sp if cur else 0) + ww; cur.append((i, w, ww))
    if cur: lines.append((cur, cw))
    return lines, sp

def captions(cr, text, t, d):
    words = text.split()
    size = 62
    lines, sp = wrap_words(cr, words, size, 900)
    nlines = len(lines)
    y0 = 1770 - (nlines - 1) * 76 / 2
    speak_d = max(0.5, d - 0.35)
    cur = int(min(len(words) - 1, t / speak_d * len(words)))
    for li, (ws, lw_) in enumerate(lines):
        x = (W - lw_) / 2; y = y0 + li * 76
        for i, w, ww in ws:
            cr.move_to(x, y); cr.text_path(w)
            src(cr, (0, 0, 0)); lw(cr, 12); cr.stroke_preserve()
            src(cr, hx("#FFD84D") if i == cur else (1, 1, 1)); cr.fill()
            x += ww + sp

def endcard(cr, t, d):
    a = ease((t - (d - 2.0)) / 0.4)
    if a <= 0: return
    rr(cr, 90, 160, W - 180, 400, 44); src(cr, (0.09, 0.05, 0.03), 0.82 * a); cr.fill()
    label(cr, "VIROU O JOGO", W / 2, 320, 96, hx("#FFC24D"), a=a)
    label(cr, "@viroujogo.historias", W / 2, 412, 50, (1, 1, 1), a=a)
    label(cr, "Segue pra mais histórias!", W / 2, 494, 44, (1, 1, 1), a=0.85 * a)

def frame(fn, text, t, d, amp, last):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
    z = 1.0 + 0.045 * (t / d)
    cr.save(); cr.translate(W / 2, H * 0.55); cr.scale(z, z); cr.translate(-W / 2, -H * 0.55)
    fn(cr, t, d, amp)
    cr.restore()
    v = cairo.RadialGradient(W / 2, H / 2, H * 0.36, W / 2, H / 2, H * 0.78)
    v.add_color_stop_rgba(0, 0, 0, 0, 0); v.add_color_stop_rgba(1, 0, 0, 0, 0.34)
    cr.rectangle(0, 0, W, H); cr.set_source(v); cr.fill()
    captions(cr, text, t, d)
    if last: endcard(cr, t, d)
    a = min(1, t / 0.18)
    if a < 1:
        cr.rectangle(0, 0, W, H); src(cr, (0, 0, 0), 1 - a); cr.fill()
    return s

def music(path, dur, sr=24000):
    t = np.arange(int(sr * dur)) / sr; out = np.zeros_like(t)
    note = lambda m: 440 * 2 ** ((m - 69) / 12)
    chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
    bar = 2.4
    for i in range(int(dur / bar) + 1):
        s0 = int(i * bar * sr)
        if s0 >= len(t): break
        s1 = min(len(t), int((i + 1) * bar * sr)); tt = t[s0:s1] - t[s0]
        env = np.minimum(1, tt / 0.5) * np.exp(-tt * 0.3)
        for m in chords[i % 4]:
            f = note(m); out[s0:s1] += 0.05 * env * (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(4 * np.pi * f * tt))
        arp = chords[i % 4] + [chords[i % 4][0] + 12]
        for k in range(8):
            a0 = s0 + int(k * bar / 8 * sr)
            if a0 >= len(t): break
            a1 = min(len(t), a0 + int(0.5 * sr)); ta = t[a0:a1] - t[a0]
            out[a0:a1] += 0.035 * np.exp(-ta * 6) * np.sin(2 * np.pi * note(arp[k % 4] + 12) * ta)
    fade = np.minimum(1, np.minimum(t / 0.8, (dur - t) / 2.0))
    out = np.clip(out * fade, -1, 1)
    import soundfile as sf
    sf.write(path, out.astype(np.float32), sr)

def render(name, still=False):
    beats = STORIES[name]
    od = f"{BASE}/{name}"; os.makedirs(od, exist_ok=True)
    voices, durs, amps = [], [], []
    for i, (text, fn) in enumerate(beats):
        p = f"{od}/v{i}.wav"
        s, sr = tts(text, p)
        voices.append((s, sr)); env = envelope(s, sr)
        dur = len(s) / sr + (2.4 if i == len(beats) - 1 else 0.45)
        durs.append(dur); amps.append(env)
    if still:
        from PIL import Image
        tiles = []
        for i, (text, fn) in enumerate(beats):
            env = amps[i]; amp = lambda tt, env=env: float(env[min(len(env) - 1, int(tt * FPS))])
            f = frame(fn, text, durs[i] * 0.6, durs[i], amp, i == len(beats) - 1)
            pth = f"{od}/s{i}.png"; f.write_to_png(pth); tiles.append(Image.open(pth).resize((216, 384)))
        o = Image.new("RGB", (216 * len(tiles), 384))
        for k, im in enumerate(tiles): o.paste(im.convert("RGB"), (k * 216, 0))
        o.save(f"{BASE}/prev_{name}.png"); return
    files = []
    for i, (text, fn) in enumerate(beats):
        env = amps[i]; amp = lambda tt, env=env: float(env[min(len(env) - 1, int(tt * FPS))])
        d = durs[i]; tmp = f"{od}/c{i}.tmp.mp4"
        pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for k in range(int(round(d * FPS))):
            pr.stdin.write(bytes(frame(fn, text, k / FPS, d, amp, i == len(beats) - 1).get_data()))
        pr.stdin.close()
        if pr.wait() == 0:
            os.replace(tmp, f"{od}/c{i}.mp4"); files.append(f"c{i}.mp4")
    open(f"{od}/lista.txt", "w").write("".join(f"file '{f}'\n" for f in files))
    sr = voices[0][1]; total = sum(int(round(d * FPS)) for d in durs) / FPS
    vo = np.zeros(int(total * sr) + sr)
    pos = 0.0
    for (s, _), d in zip(voices, durs):
        st = int((pos + 0.12) * sr); vo[st:st + len(s)] += s; pos += int(round(d * FPS)) / FPS
    import soundfile as sf
    sf.write(f"{od}/voz.wav", vo.astype(np.float32), sr)
    music(f"{od}/musica.wav", total + 1, sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{od}/lista.txt", "-c", "copy", f"{od}/junto.mp4"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{od}/junto.mp4", "-i", f"{od}/voz.wav", "-i", f"{od}/musica.wav",
                    "-filter_complex", "[1:a]volume=1.6[v];[2:a]volume=0.55[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", f"{BASE}/{name}.mp4"], check=True)

if __name__ == "__main__":
    mode = sys.argv[1]; names = sys.argv[2:] or list(STORIES)
    for n in names:
        render(n, still=(mode == "still"))
