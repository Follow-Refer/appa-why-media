"""손가락 도장 꼬불꼬불이 친구랑 달라!(12/16): 상황(하원길, 유치원에서 찍은 손가락 도장 종이를 든 아이)
→ 답(종이 위 두 도장: 세 군데에서 물결이 퍼져 만나며 꼬불꼬불이 생김. 출발점이 달라 무늬가 다름
→ 친구 도장이 빠지고 코알라가 쏙, 코알라 도장은 내 것과 꼭 닮음).
사용: python3 example_fingerprint_koala_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import numpy as np
import vid
from vid import *
from example_yawn_catch_v5 import lab, face, FBW, LT, LM, LG, KID_SHIRT, DAD_SHIRT, PANTS

SKY_T, SKY_B = (200, 212, 238), (240, 234, 244)
WALK = (226, 220, 212); WALK_D = (212, 204, 196); GRASS = (190, 214, 186)
PAPER = (255, 253, 248); PAPER_E = (226, 220, 230)
INK_ME = (232, 150, 120); INK_FR = (140, 160, 210); INK_KO = (150, 176, 150)
KOALA = (178, 180, 190); KOALA_L = (214, 214, 222); KOALA_N = (92, 88, 104)

# ---------- 지문 무늬: 출발점에서 물결이 퍼져 만나는 모양 ----------
PRX, PRY = 150, 196          # 도장 타원 반지름(1080 기준)
YY, XX = np.mgrid[-PRY:PRY+1, -PRX:PRX+1].astype(float)
INSIDE = (XX/PRX)**2 + (YY/PRY)**2 <= 1.0
LAMBDA = 17.0

ME = [((0.00, 0.12), 0.0), ((0.0, -1.25), 0.25), ((0.0, 1.30), 0.15)]          # (출발점(정규화), 늦게 출발)
FRIEND = [((0.42, 0.30), 0.35), ((-0.45, -1.20), 0.0), ((0.55, 1.25), 0.45)]
KOALA_P = [((0.04, 0.16), 0.0), ((0.03, -1.22), 0.25), ((-0.02, 1.28), 0.18)]

def field(starts, speed=130.0):
    f = np.full(XX.shape, 1e9)
    for (sx, sy), dl in starts:
        dd = np.hypot(XX - sx*PRX, (YY - sy*PRY)) + dl*speed
        f = np.minimum(f, dd)
    return f

F_ME, F_FR, F_KO = field(ME), field(FRIEND), field(KOALA_P)

def print_img(fld, ink, R, alpha=1.0):
    """R: 지금까지 퍼진 물결 거리. 반환 RGBA 도장 이미지."""
    ridge = (np.sin(2*np.pi*fld/LAMBDA) > 0.15) & (fld <= R) & INSIDE
    soft = np.clip((R - fld)/30.0, 0, 1)
    a = (ridge * soft * 235 * alpha).astype(np.uint8)
    arr = np.zeros(XX.shape + (4,), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = ink
    arr[..., 3] = a
    return Image.fromarray(arr, 'RGBA')

def paste_print(im, fld, ink, cx, cy, R, alpha=1.0, scale=1.0):
    p = print_img(fld, ink, R, alpha)
    if scale != 1.0: p = p.resize((int(p.width*scale), int(p.height*scale)))
    im.paste(p, (int(cx - p.width/2), int(cy - p.height/2)), p)

def start_dots(d, starts, cx, cy, k):
    if k <= 0: return
    for (sx, sy), _ in starts:
        x, y = cx + sx*PRX, cy + max(-0.92, min(0.92, sy))*PRY
        r = 12 + 6*k
        d.ellipse([x-r, y-r, x+r, y+r], fill=(250, 206, 110))

# ---------- 장면 1: 하원길, 도장 종이 든 아이 ----------
S1 = int(3.6*F)
GY1 = 900

def sky(d, gy):
    for yy in range(0, gy):
        d.line([(0, yy), (W, yy)], fill=mix(SKY_T, SKY_B, yy/gy))

def holder(im, d, cx, gy, s, head_r, t):
    """종이를 앞에 든 아이. 팔은 몸 옆 짧은 길이 그대로, 손만 종이 양옆에."""
    leg = 130*s; torso = 170*s; hip = gy-leg; sh = hip-torso
    for dx in (-30*s, 30*s):
        d.rounded_rectangle([cx+dx-22*s, hip-10*s, cx+dx+22*s, gy], radius=int(20*s), fill=PANTS)
        d.ellipse([cx+dx-28*s, gy-18*s, cx+dx+28*s, gy+8*s], fill=SKIN)
    d.rounded_rectangle([cx-72*s, sh, cx+72*s, hip+18*s], radius=int(46*s), fill=KID_SHIRT)
    for dx in (-1, 1):
        x0 = cx+dx*72*s
        d.rounded_rectangle([x0-20*s, sh+18*s, x0+20*s, sh+120*s], radius=int(20*s), fill=KID_SHIRT)
    wob = 6*s*math.sin(t*7) if t > 0.6 else 0     # 종이 살랑살랑
    px0, py0, px1, py1 = cx-120*s, sh+40*s+wob, cx+120*s, sh+190*s+wob
    d.rounded_rectangle([px0, py0, px1, py1], radius=int(10*s), fill=PAPER, outline=PAPER_E, width=3)
    sc = 0.30*s
    paste_print(im, F_ME, INK_ME, cx-58*s, (py0+py1)/2, 999, scale=sc)
    paste_print(im, F_FR, INK_FR, cx+58*s, (py0+py1)/2, 999, scale=sc)
    d = ImageDraw.Draw(im)
    for dx in (-1, 1):
        hx = cx+dx*104*s; hy = sh+118*s+wob
        d.ellipse([hx-20*s, hy-20*s, hx+20*s, hy+20*s], fill=SKIN)
    face(d, cx, sh-head_r+8*s, head_r, 0, 'wow' if t > 1.0 else 'smile')
    return d

def stander_plain(d, cx, gy, s, shirt, head_r):
    leg = 130*s; torso = 170*s; hip = gy-leg; sh = hip-torso
    for dx in (-30*s, 30*s):
        d.rounded_rectangle([cx+dx-22*s, hip-10*s, cx+dx+22*s, gy], radius=int(20*s), fill=PANTS)
        d.ellipse([cx+dx-28*s, gy-18*s, cx+dx+28*s, gy+8*s], fill=SKIN)
    d.rounded_rectangle([cx-72*s, sh, cx+72*s, hip+18*s], radius=int(46*s), fill=shirt)
    for dx in (-1, 1):
        x0 = cx+dx*72*s
        d.rounded_rectangle([x0-20*s, sh+18*s, x0+20*s, sh+130*s], radius=int(20*s), fill=shirt)
        d.ellipse([x0-18*s, sh+118*s, x0+18*s, sh+152*s], fill=SKIN)
    face(d, cx, sh-head_r+8*s, head_r, 0, 'smile')

def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky(d, GY1-160)
    d.rectangle([0, GY1-160, W, GY1-110], fill=GRASS)
    d.rectangle([0, GY1-110, W, H], fill=WALK)
    for x in range(-60, W, 180): d.line([x, GY1-110, x-40, H], fill=WALK_D, width=5)
    stander_plain(d, 330, GY1+20, 1.15, DAD_SHIRT, 70)
    d = holder(im, d, 700, GY1+20, 0.9, 58, t)
    d.text((W/2, 80), '친구 거랑 꼬불꼬불이 달라!', font=FBW, fill=TXT, anchor='mm')
    return im

# ---------- 장면 2: 물결이 퍼져 꼬불꼬불 → 코알라 ----------
S2 = int(14.4*F)
MX, FX, PY = 320, 760, 540
GROW0, GROW1 = 1.4, 7.2        # 물결이 퍼지는 시간(천천히)
RMAX = 460.0
KO_IN0, KO_IN1 = 9.0, 10.4     # 코알라 들어옴
KO_G0, KO_G1 = 10.4, 12.0      # 코알라 도장 생김

def koala(d, cx, cy, r):
    """동그란 회색 얼굴 + 복슬 귀 + 큰 코. 앞발 하나를 얼굴 옆에 살짝."""
    for ex in (-1, 1):
        ax = cx + ex*r*0.92; ay = cy - r*0.55
        d.ellipse([ax-r*0.55, ay-r*0.55, ax+r*0.55, ay+r*0.55], fill=KOALA)
        d.ellipse([ax-r*0.32, ay-r*0.32, ax+r*0.32, ay+r*0.32], fill=KOALA_L)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=KOALA)
    for ex in (-1, 1):
        d.ellipse([cx+ex*r*0.42-r*0.09, cy-r*0.18, cx+ex*r*0.42+r*0.09, cy], fill=INK)
    d.rounded_rectangle([cx-r*0.22, cy-r*0.10, cx+r*0.22, cy+r*0.42], radius=int(r*0.2), fill=KOALA_N)
    d.arc([cx-r*0.2, cy+r*0.38, cx+r*0.2, cy+r*0.68], 30, 150, fill=INK, width=max(3, int(r*0.05)))

def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), (236, 232, 242)); d = ImageDraw.Draw(im)
    # 큰 종이
    d.rounded_rectangle([60, 170, W-60, 960], radius=30, fill=PAPER, outline=PAPER_E, width=4)
    d.text((W/2, 80), '꼬불꼬불은 이렇게 생겨', font=FBW, fill=TXT, anchor='mm')
    R = RMAX*ease((t-GROW0)/(GROW1-GROW0))
    # 도장 자리(옅은 타원)
    for cx in (MX, FX):
        d.ellipse([cx-PRX, PY-PRY, cx+PRX, PY+PRY], outline=(236, 230, 238), width=4)
    start_dots(d, ME, MX, PY, max(0, 1-abs(t-1.1)/0.8) if t < GROW0+0.6 else 0)
    start_dots(d, FRIEND, FX, PY, max(0, 1-abs(t-1.1)/0.8) if t < GROW0+0.6 else 0)
    paste_print(im, F_ME, INK_ME, MX, PY, R)
    fr_a = 1 - ease((t-8.4)/0.8)
    if fr_a > 0: paste_print(im, F_FR, INK_FR, FX, PY, R, alpha=fr_a)
    d = ImageDraw.Draw(im)
    # 코알라: 오른쪽 아래에서 쏙
    k = ease((t-KO_IN0)/(KO_IN1-KO_IN0))
    if k > 0:
        koala(d, 905 + (1-k)*360, 880, 88)
        Rk = RMAX*ease((t-KO_G0)/(KO_G1-KO_G0))
        if Rk > 0:
            d.ellipse([FX-PRX, PY-PRY, FX+PRX, PY+PRY], fill=PAPER, outline=(236, 230, 238), width=4)
            paste_print(im, F_KO, INK_KO, FX, PY, Rk)
            d = ImageDraw.Draw(im)
    lab(im, '나', (MX, PY+PRY+60), LT, t, 0.4)
    lab(im, '친구', (FX, PY+PRY+60), LM, t, 0.4, 8.6)
    lab(im, '코알라', (FX-150, PY+PRY+60), LG, t, KO_IN1)
    lab(im, '닮았다!', (W/2, 250), LT, t, KO_G1+0.3)
    return im

if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/fingerprint_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('fingerprint', s1, S1, s2, S2, out,
              preview=[(s1, int(2.0*F), S1), (s2, int(4.0*F), S2), (s2, int(7.8*F), S2), (s2, int(13.5*F), S2)])
