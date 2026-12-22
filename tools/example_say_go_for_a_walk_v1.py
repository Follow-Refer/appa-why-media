"""appa say: "Let's go for a walk."(거실, 해가 난 오후). 한 장면 안에서만: 창밖에 해가 나 있고,
아빠가 거실에 서서 말한다. 블록을 쌓던 첫째가 고개를 들고(천천히 한 번, 보통 속도로 한 번),
아빠 옆으로 걸어와 선다(행동이 끝날 때 한 번 더). 소파에서 둘째를 안은 엄마가 "Sounds good!".
아이 목소리는 합성하지 않는다. 마지막 3초 이상 멈춤. 팔 길이는 고정.
사용: python3 example_say_go_for_a_walk_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 238, 246); FLOOR = (228, 216, 200); BOARD = (236, 226, 212)
SKY = (214, 232, 244); FRAME = (250, 248, 252); SUN = (246, 214, 140)
TREE = (170, 206, 176); SOFA = (196, 208, 232); SOFA_D = (170, 186, 218)
DAD_SHIRT = (160, 200, 170); KID_SHIRT = (246, 214, 140); MOM_SHIRT = (240, 196, 200)
PANTS = (150, 170, 210); HAIR = (120, 96, 82); BLANKET = (250, 240, 214)
BLOCKS = [(232, 150, 120), (140, 160, 210), (160, 200, 170), (246, 214, 140)]

EN, KO = "Let's go for a walk.", '산책 가자'
T_SLOW, T_NORM, T_AGAIN, T_MOM = 2.3, 5.0, 9.1, 11.0
W0, W1 = 6.6, 8.7
TOTAL = 15.5
GY = 1000
DX = 220
K0, K1 = 590, 450


def lerp(a, b, k): return a+(b-a)*k


def arm(d, sx, sy, hx, hy, col, w=40):
    d.line([sx, sy, hx, hy], fill=col, width=w)
    d.ellipse([sx-w/2, sy-w/2, sx+w/2, sy+w/2], fill=col)
    d.ellipse([hx-w*0.55, hy-w*0.55, hx+w*0.55, hy+w*0.55], fill=SKIN)


def room(d, t):
    d.rectangle([0, 900, W, H], fill=FLOOR)
    for x in range(0, W, 180): d.line([x, 900, x, H], fill=BOARD, width=4)
    # 창(오른쪽 위): 하늘, 해, 나무
    d.rounded_rectangle([660, 400, 1040, 640], radius=16, fill=FRAME)
    d.rectangle([678, 418, 1022, 622], fill=SKY)
    glow = 4*math.sin(t*1.5)
    d.ellipse([930-44-glow, 450-44-glow, 930+44+glow, 450+44+glow], fill=SUN)
    d.rectangle([742, 560, 756, 622], fill=(196, 170, 150)); d.ellipse([700, 500, 800, 590], fill=TREE)
    d.line([850, 418, 850, 622], fill=FRAME, width=10)


def sofa(d):
    d.rounded_rectangle([700, 690, 1060, 840], radius=40, fill=SOFA)
    d.rounded_rectangle([680, 780, 1080, 900], radius=36, fill=SOFA_D)
    for x in (730, 1030): d.rectangle([x-10, 900, x+10, 940], fill=(150, 140, 160))


def mom(d, t):
    cx = 880
    d.rounded_rectangle([cx-74, 560, cx+74, 700], radius=40, fill=HAIR)
    for dx in (-30, 30):
        d.rounded_rectangle([cx+dx-24, 820, cx+dx+24, 960], radius=20, fill=PANTS)
        d.ellipse([cx+dx-28, 944, cx+dx+28, 976], fill=SKIN)
    d.rounded_rectangle([cx-78, 680, cx+78, 850], radius=50, fill=MOM_SHIRT)
    # 안긴 둘째(포대기)
    d.rounded_rectangle([cx-72, 730, cx+40, 800], radius=34, fill=BLANKET)
    face(d, cx-62, 752, 34, 0, 'smile', baby=True)
    d.ellipse([cx+20, 750, cx+60, 790], fill=SKIN)
    face(d, cx, 620, 70, 0, 'smile')
    speak_mark(d, cx+96, 610, t, T_MOM, T_MOM+1.0)


def dad(d, t):
    cx = DX
    for dx in (-36, 36):
        d.rounded_rectangle([cx+dx-28, 760, cx+dx+28, GY], radius=26, fill=PANTS)
        d.ellipse([cx+dx-32, GY-20, cx+dx+32, GY+12], fill=SKIN)
    d.rounded_rectangle([cx-98, 530, cx+98, 780], radius=68, fill=DAD_SHIRT)
    arm(d, cx-88, 560, cx-116, 720, DAD_SHIRT)
    k = ease((t-T_SLOW)/0.8)                       # 오른손: 창 쪽으로 살짝 들기
    arm(d, cx+88, 560, cx+124+20*k, 720-50*k, DAD_SHIRT)
    face(d, cx, 444, 92, 0, 'smile')
    for on, dur in ((T_SLOW, 1.9), (T_NORM, 1.6), (T_AGAIN, 1.6)):
        speak_mark(d, cx+116, 444, t, on, on+dur)


def blocks(d):
    x0 = 672
    for i, (bx, by) in enumerate(((x0, 990), (x0+64, 990), (x0+32, 936))):
        d.rounded_rectangle([bx, by-54, bx+58, by], radius=8, fill=BLOCKS[i])


def kid(d, t):
    p = ease((t-W0)/(W1-W0)); cx = lerp(K0, K1, p)
    walking = W0 < t < W1
    bob = -6*abs(math.sin((t-W0)*math.pi*2.2)) if walking else 0
    s = 0.95; hip = GY-130*s; sh = hip-170*s+bob
    for j, dx in enumerate((-28, 28)):
        lift = (8*math.sin((t-W0)*math.pi*2.2+j*math.pi)) if walking else 0
        d.rounded_rectangle([cx+dx-21, hip-10, cx+dx+21, GY-max(0, lift)], radius=19, fill=PANTS)
        d.ellipse([cx+dx-27, GY-18-max(0, lift), cx+dx+27, GY+8-max(0, lift)], fill=SKIN)
    d.rounded_rectangle([cx-66, sh, cx+66, hip+17], radius=44, fill=KID_SHIRT)
    if t < W0:                                     # 블록 쪽으로 손
        arm(d, cx+60, sh+26, cx+96, sh+120, KID_SHIRT, 34)
    else:
        arm(d, cx+60, sh+26, cx+76, sh+132, KID_SHIRT, 34)
    arm(d, cx-60, sh+26, cx-76, sh+132, KID_SHIRT, 34)
    mood = 'wow' if T_SLOW+0.4 < t < W1 else 'smile'
    face(d, cx, sh-58, 72, 0, mood)
    if T_SLOW+0.3 < t < T_SLOW+1.2:                 # 고개 드는 순간 작은 표시
        a = (t-T_SLOW-0.3)/0.9
        for k in (-1, 1):
            d.line([cx+k*86, sh-130, cx+k*(98+8*a), sh-150-8*a], fill=(232, 150, 120), width=6)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    room(d, t)
    d.text((W/2, 64), '거실, 해가 난 오후', font=FTI, fill=TXT, anchor='mm')
    sofa(d); mom(d, t); blocks(d); dad(d, t); kid(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 200, a, min(1, max(0, (t-3.5)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_MOM, tts('Sounds good!', MOM, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('go_for_a_walk', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 4.2, 7.6, 14.5))
