"""철봉에 귀 대니까 똑똑 소리가 귀 옆에서 나!(12/14): 상황(놀이터 철봉, 아이는 한쪽 끝에 귀를 대고 아빠는 저쪽 끝을 똑똑)
→ 답(위: 귀를 뗀 아이 - 소리 동그라미가 사방으로 퍼지며 옅어져 조그맣게 / 아래: 귀를 댄 아이 - 떨림이 철봉을 따라 쭉 달려와 귀에 쏙).
사용: python3 example_bar_tap_sound_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import numpy as np
import vid
from vid import *
from example_yawn_catch_v5 import lab, face, stander, FBW, LT, LM, LG, KID_SHIRT, DAD_SHIRT, PANTS

SKY_T, SKY_B = (200, 212, 238), (240, 234, 244)
GROUND = (226, 214, 190); GROUND_D = (210, 198, 176)
BAR = (150, 170, 214); BAR_D = (120, 140, 190); POST = (232, 160, 132)
PULSE = (250, 206, 110); RING = (236, 150, 120)


def sky(d, gy):
    for yy in range(0, gy):
        d.line([(0, yy), (W, yy)], fill=mix(SKY_T, SKY_B, yy/gy))


def bar(d, x0, x1, y, gy, th=16):
    for x in (x0, x1):
        d.rounded_rectangle([x-th*0.8, y-th*0.6, x+th*0.8, gy], radius=int(th*0.6), fill=POST)
    d.rounded_rectangle([x0, y-th/2, x1, y+th/2], radius=int(th/2), fill=BAR)
    d.line([x0+8, y-th/2+4, x1-8, y-th/2+4], fill=mix(BAR, (255, 255, 255), 0.4), width=3)


def kid_ear_y(gy, s, r):
    return gy-300*s-r+8*s


def dad_tapper(d, cx, gy, s, r, bar_y, tk=0.0, mood='smile'):
    """서 있는 아빠. 왼팔(화면 왼쪽)만 짧게 들어 주먹이 철봉 위에. tk: 두드림(0~1) 손 살짝 들림."""
    leg = 130*s; torso = 170*s; hip = gy-leg; sh = hip-torso
    for dx in (-30*s, 30*s):
        d.rounded_rectangle([cx+dx-22*s, hip-10*s, cx+dx+22*s, gy], radius=int(20*s), fill=PANTS)
        d.ellipse([cx+dx-28*s, gy-18*s, cx+dx+28*s, gy+8*s], fill=SKIN)
    # 들어 올린 팔(어깨 → 철봉, 짧게)
    fx = cx-72*s-46*s; fy = bar_y-18*s-10*s*tk
    d.line([cx-60*s, sh+30*s, fx+10*s, fy+6*s], fill=DAD_SHIRT, width=int(40*s))
    d.rounded_rectangle([cx-72*s, sh, cx+72*s, hip+18*s], radius=int(46*s), fill=DAD_SHIRT)
    x0 = cx+72*s
    d.rounded_rectangle([x0-20*s, sh+18*s, x0+20*s, sh+130*s], radius=int(20*s), fill=DAD_SHIRT)
    d.ellipse([x0-18*s, sh+118*s, x0+18*s, sh+152*s], fill=SKIN)
    d.ellipse([fx-20*s, fy-18*s, fx+20*s, fy+20*s], fill=SKIN)
    face(d, cx, sh-r+8*s, r, 0, mood)
    return fx, bar_y


def sparkle(d, x, y, k, col=PULSE, size=30):
    if k <= 0: return
    for a in range(0, 360, 45):
        ra = math.radians(a); L = size*(0.6+0.6*k) * (1.0 if a % 90 == 0 else 0.6)
        d.line([x+math.cos(ra)*size*0.35, y+math.sin(ra)*size*0.35, x+math.cos(ra)*L, y+math.sin(ra)*L], fill=col, width=6)


def ear(d, cx, cy, r):
    """머리 오른쪽에 작은 귀(철봉에 닿은 쪽)."""
    d.ellipse([cx+r*0.82, cy-r*0.22, cx+r*1.12, cy+r*0.26], fill=SKIN, outline=mix(SKIN, INK, 0.35), width=3)


def tap_k(t, t0, dur=0.35):
    u = (t-t0)/dur
    return max(0.0, 1-abs(u*2-1)) if 0 <= u <= 1 else 0.0


# ---------------- 장면 1: 놀이터 철봉 ----------------
S1 = int(3.6*F)
GY1 = 900
KS1, KR1 = 0.55, 50
KX1 = 230
BY1 = kid_ear_y(GY1+30, KS1, KR1)
TAPS1 = [1.1, 1.8, 2.5]


def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky(d, GY1-120)
    d.rectangle([0, GY1-120, W, H], fill=GROUND)
    for x in range(-40, W, 160): d.line([x, GY1+60, x+60, GY1+60], fill=GROUND_D, width=6)
    bar(d, 150, 960, BY1, GY1+10)
    tk = max(tap_k(t, t0) for t0 in TAPS1)
    fx, fy = dad_tapper(d, 830, GY1+30, 0.80, 62, BY1, tk)
    for t0 in TAPS1:
        sparkle(d, fx-10, BY1, tap_k(t, t0+0.05, 0.5), size=26)
    stander(d, KX1, GY1+30, KS1, 0, KID_SHIRT, KR1, mood='wow' if t > 1.3 else 'smile')
    ear(d, KX1, BY1, KR1)
    # 귀가 닿은 쪽(철봉) 옆에 반짝
    for t0 in TAPS1:
        sparkle(d, KX1+KR1+18, BY1-KR1-10, tap_k(t, t0+0.15, 0.5), size=20)
    d.text((W/2, 80), '똑똑 소리가 귀 옆에서 나!', font=FBW, fill=TXT, anchor='mm')
    return im


# ---------------- 장면 2: 귀를 떼면 / 귀를 대면 ----------------
S2 = int(13.4*F)
KS2, KR2 = 0.40, 36
DS2, DR2 = 0.58, 46
LANES = [(500, False), (960, True)]   # (바닥 y, 귀를 댔나)
KX2 = 170; DX2 = 880; BX0 = 250
TAPS2 = [1.2, 5.6]
RING_SPEED = 170   # px/s, 공기
PULSE_DUR = 0.7    # 철봉은 금방(실제로 열 배 넘게 빠름)


def lane(im, d, gy, touch, t):
    by = kid_ear_y(gy, KS2, KR2)
    d.rectangle([0, gy-60, W, gy+40], fill=GROUND)
    bx0 = KX2+KR2-6 if touch else BX0
    bar(d, bx0 if touch else BX0, DX2+60, by, gy-10, th=13)
    tk = max(tap_k(t, t0) for t0 in TAPS2)
    fx, fy = dad_tapper(d, DX2, gy, DS2, DR2, by, tk)
    tip = fx-14
    heard = 0.0
    if not touch:
        # 소리 동그라미: 사방으로 퍼지며 옅어짐
        rl = Image.new('RGBA', im.size, (0, 0, 0, 0)); rd = ImageDraw.Draw(rl)
        for t0 in TAPS2:
            for j in range(3):
                dt = t-t0-j*0.45
                if dt <= 0: continue
                r = dt*RING_SPEED
                a = max(0.0, 1-r/760)
                if a <= 0.02: continue
                col = mix(SKY_B, RING, a)
                w = max(2, int(9*a))
                rd.ellipse([tip-r, by-r, tip+r, by+r], outline=col+(255,), width=w)
            reach = (tip-KX2)/RING_SPEED
            heard = max(heard, tap_k(t, t0+reach, 0.9)*0.35)
        rl = rl.crop((0, 130, W, 546)); base = im.crop((0, 130, W, 546)).convert('RGBA')
        im.paste(Image.alpha_composite(base, rl).convert('RGB'), (0, 130))
    else:
        for t0 in TAPS2:
            u = (t-t0)/PULSE_DUR
            if 0 <= u <= 1:
                px = tip+(bx0+10-tip)*ease(u)
                d.rounded_rectangle([px-46, by-16, px+46, by+16], radius=16, fill=PULSE)
                for k in range(1, 4):
                    q = px+k*34
                    if q < tip:
                        d.rounded_rectangle([q-14, by-9, q+14, by+9], radius=9, fill=mix(PULSE, (255, 240, 210), 0.25*k))
            heard = max(heard, tap_k(t, t0+PULSE_DUR, 1.0))
    mood = 'wow' if (touch and t > TAPS2[0]+PULSE_DUR) else 'smile'
    stander(d, KX2, gy, KS2, 0, KID_SHIRT, KR2, mood=mood)
    if touch: ear(d, KX2, by, KR2)
    if heard > 0:
        sparkle(d, KX2-KR2-26, by-KR2-6, heard, size=20+30*heard)
    return by, tip


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky(d, H)
    d.line([(40, 548), (W-40, 548)], fill=mix(SKY_B, (255, 255, 255), 0.7), width=4)
    by_a, tip = lane(im, d, LANES[0][0], False, t)
    by_b, _ = lane(im, d, LANES[1][0], True, t)
    d.text((W/2, 70), '귀를 떼면? 귀를 대면?', font=FBW, fill=TXT, anchor='mm')
    lab(im, '공기: 퍼져요', (560, by_a-150), LM, t, 2.2)
    lab(im, '작게', (KX2+40, by_a-110), LM, t, 4.6)
    lab(im, '철봉: 쭉!', (560, by_b+90), LT, t, 1.9+0.3)
    lab(im, '귀에 쏙', (KX2+60, by_b-130), LT, t, 2.6)
    return im


def sounds(total, sr):
    n = int(total*sr); y = np.zeros(n); tt = np.arange(n)/sr
    def tok(t0, amp):
        k = int(t0*sr); m = int(0.18*sr)
        if k+m > n: return
        s = np.arange(m)/sr
        y[k:k+m] += amp*np.sin(2*np.pi*820*s)*np.exp(-s*38)
    off = S1/F-1.0
    for t0 in TAPS1: tok(t0, 0.25)
    for t0 in TAPS2:
        tok(off+t0, 0.18)
        tok(off+t0+PULSE_DUR, 0.30)
    return y


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/bar_tap_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('bartap', s1, S1, s2, S2, out, sounds=sounds,
              preview=[(s1, int(1.9*F), S1), (s2, int(1.6*F), S2), (s2, int(3.5*F), S2), (s2, int(12.0*F), S2)])
