"""그네 줄 완전 얼음이야!(12/2): 상황(놀이터, 쇠 그네 줄 잡았다 손 뗌, 옆 나무 벤치) → 답(쇠와 나무 온도는 똑같은데, 쇠는 손의 따뜻함을 쏙쏙 빨리 가져감).
사용: python3 example_cold_swing_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, HAIR, FBW, LT, LM, LG
from example_mirror_hand_v5 import FHD

SKY_T, SKY_B = (206, 216, 236), (238, 234, 244)
GROUND = (226, 218, 204); SAND = (236, 226, 206)
METAL = (176, 186, 204); METAL_D = (140, 152, 176); METAL_L = (226, 232, 242)
WOOD = (206, 170, 130); WOOD_D = (176, 140, 104); WOOD_L = (222, 192, 156)
SEAT = (150, 170, 210); COAT = (232, 170, 160); COAT_D = (214, 148, 140)
HAT = (140, 160, 210); WARM = (246, 170, 120)
COLD_SKIN = (226, 228, 240)


def sky(d, top=0, bottom=H):
    for y in range(top, bottom):
        d.line([(0, y), (W, y)], fill=mix(SKY_T, SKY_B, (y-top)/(bottom-top)))


def chain(d, x, y0, y1):
    y = y0
    k = 0
    while y < y1:
        if k % 2 == 0: d.ellipse([x-11, y, x+11, y+34], outline=METAL_D, width=6)
        else: d.line([x, y-4, x, y+30], fill=METAL_D, width=7)
        y += 26; k += 1


def bench(d, x0, y, w):
    for k in range(3):  # 등받이·앉는 판 나무 판자
        d.rounded_rectangle([x0, y-150+k*44, x0+w, y-118+k*44], radius=10, fill=WOOD if k != 1 else WOOD_L)
    d.rounded_rectangle([x0-10, y-30, x0+w+10, y+6], radius=12, fill=WOOD)
    d.line([x0+20, y-14, x0+w-20, y-14], fill=WOOD_D, width=3)
    for lx in (x0+30, x0+w-30):
        d.rectangle([lx-10, y+6, lx+10, y+90], fill=WOOD_D)


def kid(d, cx, gy, s, mood, hand):
    """겨울 옷 입은 여섯 살(앞모습). hand: 오른손 위치 (x,y) — 몸 가까이 짧게."""
    d.rounded_rectangle([cx-90*s, gy-300*s, cx+90*s, gy-60*s], radius=int(60*s), fill=COAT)
    sh = (cx+60*s, gy-250*s)
    d.line([sh, hand], fill=COAT_D, width=int(44*s))
    d.ellipse([hand[0]-26*s, hand[1]-26*s, hand[0]+26*s, hand[1]+26*s], fill=SKIN)
    d.line([cx-70*s, gy-250*s, cx-100*s, gy-140*s], fill=COAT_D, width=int(44*s))
    d.ellipse([cx-124*s, gy-166*s, cx-76*s, gy-118*s], fill=SKIN)
    for lx in (cx-44*s, cx+44*s):
        d.rounded_rectangle([lx-30*s, gy-80*s, lx+30*s, gy], radius=int(14*s), fill=(150, 170, 210))
    r = 92*s; hy = gy-300*s-r+14*s
    face(d, cx, hy, r, 0, mood=mood)
    d.chord([cx-r-6, hy-r-18, cx+r+6, hy+r*0.1], 180, 360, fill=HAT)
    d.ellipse([cx-20*s, hy-r-44*s, cx+20*s, hy-r-4*s], fill=(240, 240, 250))
    d.rounded_rectangle([cx-80*s, gy-312*s, cx+80*s, gy-278*s], radius=int(16*s), fill=(246, 214, 140))  # 목도리


# ---------------- 장면 1: 놀이터 ----------------
S1 = int(4.4*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky(d, 0, 820); d.rectangle([0, 820, W, H], fill=GROUND)
    d.ellipse([140, 860, 620, 940], fill=SAND)
    d.text((W/2, 80), '그네 줄 완전 얼음!', font=FBW, fill=TXT, anchor='mm')
    # 그네 틀
    d.line([140, 250, 640, 250], fill=METAL, width=30)
    d.line([170, 250, 110, 900], fill=METAL, width=26); d.line([610, 250, 670, 900], fill=METAL, width=26)
    chain(d, 330, 266, 700); chain(d, 470, 266, 700)
    d.rounded_rectangle([300, 694, 500, 730], radius=16, fill=SEAT)
    d.line([300, 262, 360, 262], fill=METAL_L, width=6)
    bench(d, 720, 830, 270)
    # 아이: 처음엔 줄을 잡고 있다가(1.5초) 손을 얼른 뗌
    pull = ease((t-1.4)/0.5)
    hand = (322 - 40*pull, 600 + 50*pull)
    kid(d, 200, 900, 1.0, 'wow' if t > 1.5 else 'smile', hand)
    if t > 1.6:  # 작은 '부르르' 표시
        for k in range(3):
            a = 200 - k*20
            d.arc([330-30-k*16, 540-30-k*16, 330+30+k*16, 540+30+k*16], 300, 60, fill=LM, width=5)
    lab(im, '얼음 같아!', (560, 420), LM, t, 1.8)
    return im


# ---------------- 장면 2: 쇠 vs 나무 ----------------
S2 = int(13.0*F)
CX = (270, 810)
SURF_Y = 640

def thermo(d, x, y, level):
    d.rounded_rectangle([x-16, y-150, x+16, y+10], radius=16, fill=(250, 250, 252), outline=(200, 204, 220), width=4)
    d.ellipse([x-30, y, x+30, y+60], fill=(140, 170, 230))
    d.rectangle([x-7, y-level, x+7, y+10], fill=(140, 170, 230))


def hand_down(d, cx, y, tint):
    """위에서 내려오는 손바닥(손등이 보임). 소매는 화면 위로 이어짐."""
    d.rounded_rectangle([cx-80, y-150, cx+80, y-90], radius=22, fill=COAT_D)  # 짧은 소매 끝만
    col = tint
    d.rounded_rectangle([cx-74, y-100, cx+74, y+6], radius=40, fill=col)
    for k in range(4):  # 손가락
        fx = cx-54+k*36
        d.rounded_rectangle([fx-15, y-20, fx+15, y+30], radius=15, fill=col)
    d.rounded_rectangle([cx+60, y-80, cx+96, y-20], radius=18, fill=col)  # 엄지


def warm_dots(d, cx, t, rate, spread, fade):
    """손에서 나온 따뜻함(작은 주황 동그라미)이 판 속으로 들어가 퍼짐."""
    n = int(t*rate)
    for k in range(n):
        born = k/rate; age = t-born
        if age > fade: continue
        f = age/fade
        side = -1 if k % 2 else 1
        x = cx + side*spread*f*(0.4 + 0.6*((k*37) % 10)/10)
        y = SURF_Y + 10 + 22*f + ((k*13) % 5 - 2)*4
        y = SURF_Y + 35 + ((k*13) % 5 - 2)*6
        r = 16 - 6*f
        d.ellipse([x-r, y-r, x+r, y+r], fill=mix(WARM, (240, 200, 180), f*0.6))


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), (240, 238, 246)); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '손의 따뜻함은 어디로?', font=FBW, fill=TXT, anchor='mm')
    d.text((CX[0], 170), '쇠', font=FHD, fill=TXT, anchor='mm')
    d.text((CX[1], 170), '나무', font=FHD, fill=TXT, anchor='mm')
    d.line([540, 150, 540, 1040], fill=(220, 216, 232), width=6)
    # 쇠 판 / 나무 판
    d.rounded_rectangle([60, SURF_Y, 480, SURF_Y+70], radius=14, fill=METAL)
    d.line([80, SURF_Y+14, 460, SURF_Y+14], fill=METAL_L, width=6)
    d.rounded_rectangle([600, SURF_Y, 1020, SURF_Y+70], radius=14, fill=WOOD)
    for gy in (SURF_Y+22, SURF_Y+46): d.arc([620, gy-10, 1000, gy+14], 190, 350, fill=WOOD_D, width=3)
    # 0~4초: 온도계 둘, 똑같은 높이
    ta = 1 - ease((t-4.0)/0.6)
    if ta > 0:
        lv = 40 + 50*ease((t-0.4)/1.6)
        for x in CX: thermo(d, x, 470, lv)
    lab(im, '똑같이 차가워', (W/2, 300), LG, t, 1.6, 4.2)
    # 4초~: 손이 내려와 판 위에 닿음
    hk = ease((t-4.2)/1.4)
    if hk > 0:
        y = 400 + (SURF_Y-2-400)*hk
        cold = ease((t-6.0)/4.0)
        if t > 5.6:
            tt = t-5.6
            warm_dots(d, CX[0], tt, 7, 205, 2.0)
            warm_dots(d, CX[1], tt, 1.2, 40, 2.6)
        hand_down(d, CX[0], y, mix(SKIN, COLD_SKIN, cold*0.55))
        hand_down(d, CX[1], y, mix(SKIN, COLD_SKIN, cold*0.12))
    lab(im, '쏙쏙!', (CX[0], 820), LT, t, 6.2)
    lab(im, '천천히', (CX[1], 820), LM, t, 7.4)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/cold_swing_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('coldswing', s1, S1, s2, S2, out,
              preview=[(s1, int(1.0*F), S1), (s1, int(3.0*F), S1), (s2, int(4.8*F), S2), (s2, int(12.5*F), S2)])
