"""하트로 불었는데 동그라미가 나왔어!(12/17): 상황(저녁 목욕, 모루 하트 틀로 비눗방울 불기 → 동그란 방울) →
답(하트 틀·네모 틀에 걸린 막을 후~ 불면 그 모양 그대로 나왔다가, 날아가며 쏙 오므라들어 둘 다 동그란 공이 됨).
사용: python3 example_heart_bubble_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import numpy as np
import vid
from vid import *
from example_yawn_catch_v5 import face, lab
from example_white_foam_v5 import tiles, overlay, TILE, TILE2, TILE2_L, TUB, TUB_D, WATER_T, EDGE

FBW = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 58, index=1)
LT = (232, 150, 120); LM = (140, 160, 210); LG = (130, 176, 146)
MORU = (240, 160, 186); MORU_D = (222, 132, 164)       # 분홍 모루
MORU2 = (150, 190, 236); MORU2_D = (120, 164, 220)     # 하늘색 모루
STICK = (214, 186, 150)

# ---------- 모양: 각도마다 반지름(하트·네모·동그라미) ----------
PHI = np.linspace(0, 2*np.pi, 241)[:-1]


def heart_r():
    t = np.linspace(0, 2*np.pi, 4000)
    x = 16*np.sin(t)**3
    y = -(13*np.cos(t) - 5*np.cos(2*t) - 2*np.cos(3*t) - np.cos(4*t)) + 2.0   # 화면 좌표(아래가 +)
    ang = np.mod(np.arctan2(y, x), 2*np.pi); rr = np.hypot(x, y)
    o = np.argsort(ang); ang, rr = ang[o], rr[o]
    r = np.interp(PHI, ang, rr, period=2*np.pi)
    return r/np.sqrt(np.mean(r**2))          # 넓이 맞춤(대략)


def square_r():
    r = 1/np.maximum(np.abs(np.cos(PHI)), np.abs(np.sin(PHI)))
    return r/np.sqrt(np.mean(r**2))


HEART, SQUARE, CIRCLE = heart_r(), square_r(), np.ones_like(PHI)


def poly(cx, cy, R, rad, sx=1.0):
    return [(cx + R*r*math.cos(p)*sx, cy + R*r*math.sin(p)) for r, p in zip(rad, PHI)]


def fuzzy_frame(d, pts, col, dcol, w=16):
    d.line(pts + [pts[0]], fill=col, width=w, joint='curve')
    for k in range(0, len(pts), 6):
        x, y = pts[k]
        d.ellipse([x-w*0.6, y-w*0.6, x+w*0.6, y+w*0.6], fill=dcol)


def soap(dl, pts, a=1.0, rainbow=True):
    """비눗방울/막: 옅은 투명 + 테두리 + 반짝 + 무지개 살짝."""
    dl.polygon(pts, fill=(255, 255, 255, int(70*a)))
    dl.line(pts + [pts[0]], fill=EDGE+(int(220*a),), width=5, joint='curve')
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); cx, cy = (x0+x1)/2, (y0+y1)/2
    rx, ry = (x1-x0)/2, (y1-y0)/2
    dl.arc([cx-rx*0.72, cy-ry*0.72, cx+rx*0.1, cy+ry*0.1], 195, 250, fill=(255, 255, 255, int(240*a)), width=9)
    if rainbow:
        for k, c in enumerate(((246, 190, 200), (246, 224, 160), (180, 220, 200), (180, 196, 236))):
            q = 0.86-k*0.05
            dl.arc([cx-rx*q, cy-ry*q, cx+rx*q, cy+ry*q], 20, 75, fill=c+(int(150*a),), width=5)


# ---------------- 장면 1: 저녁 목욕, 하트 틀로 후~ ----------------
S1 = int(3.8*F)
HFX, HFY, HFR = 672, 468, 46        # 아이 손의 작은 하트 틀


def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), TILE); d = ImageDraw.Draw(im); tiles(d)
    d.text((W/2, 80), '하트로 불었는데 동그라미!', font=FBW, fill=TXT, anchor='mm')
    # 몸(어깨까지 물에 잠김)
    d.rounded_rectangle([380, 560, 620, 760], radius=70, fill=SKIN)
    # 오른손: 몸 가까이, 짧은 팔. 손에서 막대가 위로, 끝에 하트 틀
    hx, hy = 652, 598
    d.line([585, 650, hx, hy+16], fill=SKIN, width=50)
    d.line([hx+6, hy-10, HFX, HFY+HFR+8], fill=STICK, width=12)
    d.ellipse([hx-40, hy-28, hx+40, hy+40], fill=SKIN)
    face(d, 500, 450, 112, 0, mood='wow' if t > 0.6 else 'smile')
    fr = poly(HFX, HFY, HFR, HEART)
    fuzzy_frame(d, fr, MORU, MORU_D, w=10)
    # 후~ 바람 결
    k = ease((t-0.6)/0.6) * (1-ease((t-2.0)/0.5))
    if k > 0:
        for j, dy in enumerate((-22, 0, 22)):
            x0 = 620 + 30*k
            d.arc([x0, 470+dy-14, x0+50, 470+dy+14], 300, 60, fill=(170, 186, 220), width=5)
    # 방울: 틀에서 나와 오른쪽 위로 둥실(이미 동그래짐)
    b = ease((t-1.0)/2.2)
    def bub(dl):
        if t < 0.9:
            soap(dl, fr, 0.8, rainbow=False)       # 틀에 걸린 막
        else:
            shape = HEART*(1-ease((t-1.0)/1.0)) + CIRCLE*ease((t-1.0)/1.0)
            cx, cy = HFX + 60 + 190*b, HFY - 20 - 210*b
            soap(dl, poly(cx, cy, 44 + 18*b, shape))
    overlay(im, bub)
    d = ImageDraw.Draw(im)
    # 욕조 + 물
    d.rounded_rectangle([90, 660, 990, 1020], radius=70, fill=TUB)
    d.rounded_rectangle([90, 660, 990, 700], radius=20, fill=TUB_D)
    d.rounded_rectangle([130, 640, 950, 690], radius=24, fill=WATER_T)
    return im


# ---------------- 장면 2: 하트 틀·네모 틀 → 둘 다 동그란 공 ----------------
S2 = int(14.2*F)
ROWS = [(330, HEART, MORU, MORU_D), (770, SQUARE, MORU2, MORU2_D)]
WX, WR = 205, 118                   # 틀 위치·크기
PUFF0, PUFF1 = 2.6, 4.6             # 후~ 부풀어 나옴
MOR0, MOR1 = 4.8, 8.0               # 날아가며 오므라듦
END_X = 760


def wand(d, cy, rad, col, dcol):
    pts = poly(WX, cy, WR, rad)
    # 막대: 틀 아래에서 화면 아래쪽으로 짧게
    bot = max(p[1] for p in pts)
    d.line([WX-10, bot, WX-70, bot+90], fill=STICK, width=18)
    fuzzy_frame(d, pts, col, dcol, w=16)
    return pts


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), TILE2); d = ImageDraw.Draw(im); tiles(d, TILE2_L)
    d.text((W/2, 80), '어떤 틀이든 동그래져', font=FBW, fill=TXT, anchor='mm')
    frames = []
    for cy, rad, col, dcol in ROWS:
        frames.append(wand(d, cy, rad, col, dcol))
    # 후~ 바람(왼쪽에서)
    k = ease((t-PUFF0+0.4)/0.6) * (1-ease((t-PUFF1)/0.6))
    if k > 0:
        for cy, *_ in ROWS:
            for dy in (-40, 0, 40):
                x0 = 30 + 30*k
                d.arc([x0, cy+dy-18, x0+60, cy+dy+18], 300, 60, fill=(150, 168, 206), width=6)

    def films(dl):
        for (cy, rad, *_), fr in zip(ROWS, frames):
            p = ease((t-PUFF0)/(PUFF1-PUFF0))         # 부풀어 나옴
            m = ease((t-MOR0)/(MOR1-MOR0))            # 오므라듦
            if p <= 0:
                soap(dl, fr, 0.9, rainbow=False)       # 틀에 걸린 납작한 막
                continue
            # 틀 안에 남는 얇은 막(점점 사라짐)
            if p < 1: soap(dl, fr, 0.9*(1-p), rainbow=False)
            # 나온 방울: 틀 모양 그대로 → 날아가며 동그라미
            wob = 0.05*math.sin((t-MOR0)*6.0)*math.exp(-max(0, t-MOR1)*0.9) if t > MOR0 else 0
            shape = rad*(1-m) + CIRCLE*m
            shape = shape*(1 + wob*np.cos(2*PHI))
            x = WX + 90*p + (END_X-WX-90)*ease((t-PUFF1+0.4)/(MOR1-PUFF1+0.4))
            bob = 10*math.sin((t-MOR1)*1.6) if t > MOR1 else 0
            R = WR*(0.55+0.45*p)*(1-0.06*m)
            soap(dl, poly(x, cy+bob, R, shape), 0.6+0.4*p)
    overlay(im, films)
    lab(im, '하트 틀', (WX+WR+170, 330), LT, t, 0.4, PUFF0+0.2)
    lab(im, '네모 틀', (WX+WR+170, 770), LM, t, 0.4, PUFF0+0.2)
    lab(im, '쏙 오므라들어', (W/2+60, 550), LG, t, MOR0+0.4, MOR1+0.6)
    lab(im, '둘 다 동그래!', (W/2+60, 550), LT, t, MOR1+1.2)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/heart_bubble_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('heartbubble', s1, S1, s2, S2, out,
              preview=[(s1, int(2.6*F), S1), (s2, int(2.0*F), S2), (s2, int(5.6*F), S2), (s2, int(13.5*F), S2)])
