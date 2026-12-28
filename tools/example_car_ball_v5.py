"""차가 이렇게 빨리 가는데 공이 왜 내 손에 다시 와?(12/29): 상황(차 뒷자리, 위로 톡 던진 공이 손에 쏙) →
답(길가에서 본 같은 순간: 차가 앞으로 가는 동안 공도 함께 앞으로 가며 길고 납작한 곡선을 그리고 다시 아이 손에. 점선 자국으로 길이를 보임).
사용: python3 example_car_ball_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import numpy as np
import vid
from vid import *
from example_seashell_sound_v5 import face, lab, KID_SHIRT

FBW = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 58, index=1)
LT = (232, 150, 120); LM = (140, 160, 210); LG = (130, 176, 146)
SEAT = (206, 196, 222); SEAT_D = (186, 176, 206); WIN = (214, 232, 244)
CARSEAT = (150, 170, 214); BALL = (240, 140, 130); BALL_L = (250, 190, 180)
CAR = (246, 214, 140); CAR_D = (222, 186, 110); ROAD = (200, 198, 210); SKY2 = (226, 236, 246)


def ball(d, x, y, r):
    d.ellipse([x-r, y-r, x+r, y+r], fill=BALL)
    d.ellipse([x-r*0.5, y-r*0.6, x-r*0.05, y-r*0.15], fill=BALL_L)


def tree(d, x, gy, s=1.0):
    d.rectangle([x-8*s, gy-110*s, x+8*s, gy], fill=BROWN)
    d.ellipse([x-55*s, gy-200*s, x+55*s, gy-90*s], fill=GREEN)


# ---------------- 장면 1: 차 안 ----------------
S1 = int(4.0*F)
def toss1(t):
    """한 번 던지는 데 1.6초, 손 높이 0 → 최고 1"""
    u = (t % 1.8)/1.6
    return 4*u*(1-u) if u < 1 else 0.0


def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.rounded_rectangle([70, 150, 1010, 520], radius=60, fill=WIN)
    for k in range(4):
        x = 1150-((t*420+k*330) % 1300)
        tree(d, x, 520, 0.9)
    d.rounded_rectangle([50, 500, 1030, 1120], radius=80, fill=SEAT, outline=SEAT_D, width=6)
    d.text((W/2, 80), '쌩쌩 달리는데…', font=FBW, fill=TXT, anchor='mm')
    # 카시트
    cx, cy, r = 540, 640, 130
    d.rounded_rectangle([cx-230, cy-200, cx+230, cy+480], radius=110, fill=CARSEAT)
    d.rounded_rectangle([cx-r*1.05, cy+r*0.85, cx+r*1.05, cy+r*3.2], radius=int(r*0.6), fill=KID_SHIRT)
    face(d, cx, cy, r, 'wow' if t > 2.2 else 'smile')
    # 벨트
    d.line([cx-r*0.9, cy+r*0.95, cx+r*0.7, cy+r*2.9], fill=(120, 130, 170), width=22)
    # 두 손(오목하게 모아 위로) — 팔은 짧게
    hy = cy+r*1.75
    bxh = cx+r*1.25
    d.line([(cx+r*0.85, cy+r*1.2), (bxh, hy+10)], fill=KID_SHIRT, width=44)
    d.ellipse([bxh-40, hy-18, bxh+40, hy+34], fill=SKIN)
    by = hy-38-330*toss1(t)
    ball(d, bxh, by, 34)
    lab(im, '다시 내 손에!', (cx, 300), LT, t, 2.0)
    return im


# ---------------- 장면 2: 길가에서 본 같은 순간 ----------------
S2 = int(14.0*F)
GY = 800
T0, T1 = 2.0, 9.0                # 던짐~받음(아주 느리게)
CAR_X0, CAR_X1 = 230, 790        # 차 가운데 x


def car_x(t):
    return CAR_X0+(CAR_X1-CAR_X0)*min(1, max(0, (t-1.0)/(T1+1.0-1.0)))


def ball_y(t):
    if t < T0 or t > T1: return 0.0
    u = (t-T0)/(T1-T0); return 4*u*(1-u)


def car(d, x, t):
    w = 560
    d.rounded_rectangle([x-w/2, GY-230, x+w/2, GY-60], radius=60, fill=CAR, outline=CAR_D, width=6)
    d.rounded_rectangle([x-w/2+90, GY-380, x+w/2-110, GY-210], radius=70, fill=CAR, outline=CAR_D, width=6)
    # 창문(뒷창에 아이)
    d.rounded_rectangle([x-w/2+120, GY-350, x-10, GY-230], radius=40, fill=WIN)
    d.rounded_rectangle([x+10, GY-350, x+w/2-140, GY-230], radius=40, fill=WIN)
    face(d, x-120, GY-280, 52, 'smile')
    for wx in (x-w/2+120, x+w/2-120):
        d.ellipse([wx-62, GY-122, wx+62, GY+2], fill=(110, 104, 126))
        d.ellipse([wx-26, GY-86, wx+26, GY-34], fill=(200, 200, 214))
        a = -(t*3.0)
        d.line([wx, GY-60, wx+24*math.cos(a), GY-60+24*math.sin(a)], fill=(160, 156, 176), width=6)


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), SKY2); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '길에서 보면', font=FBW, fill=TXT, anchor='mm')
    d.rectangle([0, GY, W, H], fill=ROAD)
    for k in range(6): d.rounded_rectangle([k*200+20, GY+120, k*200+120, GY+136], radius=8, fill=(240, 238, 246))
    d.rectangle([0, GY-8, W, GY], fill=GREEN_D)
    for tx in (130, 520, 930): tree(d, tx, GY-6, 0.8)
    cx = car_x(t)
    car(d, cx, t)
    kx = cx-120; hand_y = GY-245
    # 지나온 공 자국(점선)
    if t > T0:
        tt = np.linspace(T0, min(t, T1), 60)
        for k, s in enumerate(tt):
            if k % 3: continue
            bx = car_x(s)-120+46; by = hand_y-85*ball_y(s)
            d.ellipse([bx-6, by-6, bx+6, by+6], fill=mix(SKY2, LT, 0.8))
    bx = kx+46; by = hand_y-85*ball_y(t)
    ball(d, bx, by, 20)
    # 던진 자리 표시(작은 깃발)
    if t > T0:
        sx = car_x(T0)-120+46
        d.line([sx, GY+10, sx, GY+70], fill=LM, width=6); d.polygon([(sx, GY+10), (sx+40, GY+24), (sx, GY+38)], fill=LM)
    if t > T1:
        ex = car_x(T1)-120+46
        d.line([ex, GY+10, ex, GY+70], fill=LT, width=6); d.polygon([(ex, GY+10), (ex+40, GY+24), (ex, GY+38)], fill=LT)
    lab(im, '차랑 같이 쭉', (520, 300), LT, t, T0+1.5)
    lab(im, '길고 납작하게', (520, GY+190), LM, t, T1+0.6)
    return im


def sounds(total, sr):
    n = int(total*sr); tt = np.arange(n)/sr; y = np.zeros(n)
    off = S1/F-1.0
    def pok(t0, f=520, amp=0.18):
        m = (tt >= t0) & (tt < t0+0.25); u = tt[m]-t0
        y[m] += amp*np.exp(-u*22)*np.sin(2*np.pi*f*u)
    for k in range(3):
        t0 = k*1.8
        if t0 < S1/F-0.8: pok(t0, 480); pok(t0+1.6, 600)
    pok(off+T0, 480); pok(off+T1, 600)
    return y


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/car_ball_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('car_ball', s1, S1, s2, S2, out, sounds=sounds,
              preview=[(s1, int(2.8*F), S1), (s2, int(4.0*F), S2), (s2, int(7.0*F), S2), (s2, int(13.0*F), S2)])
