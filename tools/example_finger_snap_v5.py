"""딱 소리 어디서 났어?(12/18): 상황(하원길, 아빠가 손가락을 딱 → 아이가 놀람)
→ 답(아빠 손을 옆에서 크게: 엄지·가운뎃손가락 꾹 → 쏙 미끄러져 손바닥 아래쪽에 탁 = 딱. 옆에서 아이 손바닥 짝과 같은 박자 → '작은 박수').
사용: python3 example_finger_snap_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import numpy as np
import vid
from vid import *
from example_yawn_catch_v5 import lab, stander, FBW, LT, LM, LG, KID_SHIRT, DAD_SHIRT
from example_bar_tap_sound_v5 import sky, dad_tapper, sparkle, GROUND, GROUND_D, PULSE

SKIN_D = (236, 206, 178); SKIN_L = (255, 238, 220)
BAG = (246, 214, 140)
TREE = (160, 200, 170); TRUNK = (196, 170, 150)


def ease_in(u):
    u = max(0.0, min(1.0, u)); return u*u


# ---------------- 장면 1: 하원길, 아빠 손에서 딱! ----------------
S1 = int(3.6*F)
GY1 = 880
SNAP1 = 1.2


def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky(d, GY1-140)
    d.rectangle([0, GY1-140, W, H], fill=GROUND)
    for x in range(-40, W, 160): d.line([x, GY1+70, x+60, GY1+70], fill=GROUND_D, width=6)
    # 나무 하나
    d.rounded_rectangle([905, 470, 935, GY1-110], radius=12, fill=TRUNK)
    d.ellipse([830, 330, 1010, 520], fill=TREE)
    # 아빠: 아이 쪽 손을 얼굴 옆에 들고 딱
    tk = 0.0
    fx, fy = dad_tapper(d, 640, GY1, 1.1, 66, 520, tk)
    k = max(0.0, 1-abs(t-SNAP1-0.15)/0.45) if t > SNAP1 else 0
    sparkle(d, fx-10, fy-30, k, size=34)
    # 아이: 가방 메고 아빠 쪽을 봄
    d.rounded_rectangle([250, 620, 330, 740], radius=24, fill=BAG)
    stander(d, 340, GY1, 0.82, 0, KID_SHIRT, 58, mood='wow' if t > SNAP1+0.3 else 'smile')
    d.text((W/2, 80), '아빠 손에서 딱!', font=FBW, fill=TXT, anchor='mm')
    return im


# ---------------- 장면 2: 크게 본 아빠 손 + 아이 손바닥 짝 ----------------
S2 = int(13.0*F)
K = (640, 446)            # 가운뎃손가락 뿌리
L, FW = 180, 60           # 손가락 길이·굵기
TH0, TH1 = 140.0, 92.0   # 시작(엄지 위) → 끝(손바닥 아래쪽)
THENAR = (690, 700)       # 엄지 뿌리 볼록한 곳(여기서 딱)
TIP_T = (480, 630)        # 엄지 끝
SW = [(2.0, 3.6), (7.4, 8.2)]   # 휘두름(천천히, 조금 빠르게)
BACK = (5.6, 6.8)               # 다시 꾹 자리로
CLAP_X, CLAP_Y = 215, 560


def snap_u(t):
    """0=엄지 위 꾹, 1=손바닥에 닿음."""
    (a0, a1), (b0, b1) = SW
    if t < a0: return 0.0
    if t < a1: return ease_in((t-a0)/(a1-a0))
    if t < BACK[0]: return 1.0
    if t < BACK[1]: return 1-ease((t-BACK[0])/(BACK[1]-BACK[0]))
    if t < b0: return 0.0
    if t < b1: return ease_in((t-b0)/(b1-b0))
    return 1.0


def capsule(d, p0, ang, length, w, col):
    a = math.radians(ang)
    p1 = (p0[0]+length*math.cos(a), p0[1]+length*math.sin(a))
    d.line([p0, p1], fill=col, width=int(w))
    for p in (p0, p1):
        d.ellipse([p[0]-w/2, p[1]-w/2, p[0]+w/2, p[1]+w/2], fill=col)
    return p1


def dad_hand(d, u, t):
    # 소매·손목
    d.rounded_rectangle([660, 800, 860, H+60], radius=60, fill=DAD_SHIRT)
    d.rounded_rectangle([690, 680, 830, 830], radius=50, fill=SKIN)
    # 손바닥(옆모습) + 엄지 뿌리 볼록
    d.rounded_rectangle([660, 400, 850, 740], radius=80, fill=SKIN)
    d.ellipse([THENAR[0]-62, THENAR[1]-70, THENAR[0]+62, THENAR[1]+70], fill=SKIN)
    # 엄지: 뿌리에서 왼쪽 위로
    d.line([THENAR, TIP_T], fill=SKIN_D, width=64)
    d.ellipse([TIP_T[0]-32, TIP_T[1]-32, TIP_T[0]+32, TIP_T[1]+32], fill=SKIN_D)
    d.ellipse([THENAR[0]-30, THENAR[1]-30, THENAR[0]+30, THENAR[1]+30], fill=SKIN_D)
    # 집게손가락(뒤, 조금 늦게 따라옴)
    th = TH0+(TH1-TH0)*u
    capsule(d, (676, 424), th+12, L-10, FW-6, SKIN_D)
    # 휘두를 때 지나간 자리(옅은 선)
    if 0.05 < u < 1.0:
        a0 = max(TH1, th); a1 = min(TH0, th+38)
        R = L+FW/2+14
        d.arc([K[0]-R, K[1]-R, K[0]+R, K[1]+R], a0, a1, fill=(210, 200, 226), width=8)
    # 가운뎃손가락(앞)
    tip = capsule(d, K, th, L, FW, SKIN)
    # 손톱
    a = math.radians(th)
    nx, ny = tip[0]-0.35*FW*math.cos(a), tip[1]-0.35*FW*math.sin(a)
    ox, oy = -math.sin(a)*FW*0.18, math.cos(a)*FW*0.18
    d.ellipse([nx-ox-15, ny-oy-15, nx-ox+15, ny-oy+15], fill=SKIN_L)
    return tip


def kid_clap(d, u):
    """옆에서 본 아이 두 손: u에 맞춰 가까워지다 1에서 맞닿음."""
    g = 120*(1-u)
    for sgn in (-1, 1):
        cx = CLAP_X+sgn*(34+g/2)
        d.rounded_rectangle([cx-40, 690, cx+40, 820], radius=30, fill=KID_SHIRT)
        d.rounded_rectangle([cx-30, CLAP_Y-110, cx+30, CLAP_Y+120], radius=30, fill=SKIN)
        # 엄지(바깥쪽 작게)
        d.ellipse([cx+sgn*30-16, CLAP_Y-20, cx+sgn*30+16, CLAP_Y+40], fill=SKIN)


def impact_k(t):
    ks = [max(0.0, 1-abs(t-(b1+0.2))/0.5) if t > b1 else 0.0 for _, b1 in SW]
    return max(ks)


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '딱도 짝도 손바닥에서', font=FBW, fill=TXT, anchor='mm')
    u = snap_u(t)
    kid_clap(d, u)
    dad_hand(d, u, t)
    k = impact_k(t)
    sparkle(d, CLAP_X, CLAP_Y-150, k, size=34)
    sparkle(d, THENAR[0]-100, THENAR[1]-70, k, size=34)
    lab(im, '꾹', (420, 470), LM, t, 0.6, SW[0][0]+0.3)
    lab(im, '짝!', (CLAP_X, 330), LG, t, SW[0][1]+0.1)
    lab(im, '여기서 딱!', (470, 790), LT, t, SW[0][1]+0.1)
    lab(im, '작은 박수!', (CLAP_X+20, 910), LT, t, SW[1][1]+0.9)
    return im


def sounds(total, sr):
    y = np.zeros(int(total*sr)+sr)
    off2 = S1/F-1.0
    rng = np.random.default_rng(3)
    for tt in [SNAP1] + [off2+b1 for _, b1 in SW]:
        n = int(0.06*sr); s = int(tt*sr)
        x = rng.standard_normal(n)*np.exp(-np.arange(n)/(0.006*sr))
        x = np.convolve(x, np.ones(6)/6, 'same')   # 덜 날카롭게
        y[s:s+n] += 0.28*x
    return y[:int(total*sr)]


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/finger_snap_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('fingersnap', s1, S1, s2, S2, out, sounds=sounds,
              preview=[(s1, int(1.5*F), S1), (s2, int(1.0*F), S2), (s2, int(3.0*F), S2), (s2, int(3.85*F), S2)])
