"""appa say: "Put your finger here."(크리스마스이브, 거실 테이블에서 선물 포장). 한 장면 안에서만:
아빠가 상자에 리본을 엇갈려 묶고 매듭을 가리키며 말한다(천천히 한 번, 보통 속도로 한 번).
첫째가 손을 뻗어 매듭에 손가락을 대고(행동이 끝날 때 한 번 더), 아빠가 나비 리본을 만든 뒤
첫째가 손을 뗀다. 둘째는 오른쪽 바운서에 누워 바라본다(리본과 떨어진 자리).
아이 목소리는 합성하지 않는다. 마지막 3초 이상 멈춤. 팔 길이는 고정 범위 안.
사용: python3 example_say_put_your_finger_here_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 238, 246); FLOOR = (228, 216, 200); BOARD = (236, 226, 212)
TABLE = (222, 200, 176); TABLE_D = (200, 178, 156)
DAD_SHIRT = (160, 200, 170); KID_SHIRT = (246, 214, 140); BABY_SUIT = (214, 232, 244)
PANTS = (150, 170, 210); HAIR = (120, 96, 82)
BOX = (240, 196, 200); BOX_D = (226, 176, 182); RIBBON = (140, 160, 210); BOUNCER = (196, 208, 232)
TREE = (170, 206, 176); TREE_D = (150, 190, 160)
LIGHTS = [(246, 214, 140), (232, 150, 120), (140, 160, 210), (250, 250, 250)]

EN, KO = 'Put your finger here.', '여기 손가락 대 줘'
T_SLOW, T_NORM, T_AGAIN = 2.3, 5.0, 8.9
R0, R1 = 6.8, 8.6          # 첫째 손 뻗기
B0, B1 = 10.4, 11.8        # 나비 리본 만들기
L0, L1 = 12.0, 12.5        # 손 떼기
TOTAL = 15.6
GY = 1000
TOP = 780                  # 테이블 윗면
KX, KY = 540, 690          # 매듭 위치
DX = 300; KCX = 770


def lerp(a, b, k): return a+(b-a)*k


def arm(d, sx, sy, hx, hy, col, w=40, finger=False):
    d.line([sx, sy, hx, hy], fill=col, width=w)
    d.ellipse([sx-w/2, sy-w/2, sx+w/2, sy+w/2], fill=col)
    d.ellipse([hx-w*0.55, hy-w*0.55, hx+w*0.55, hy+w*0.55], fill=SKIN)
    if finger:                                   # 검지 하나 (손 방향으로 짧게)
        L = math.hypot(hx-sx, hy-sy) or 1; ux, uy = (hx-sx)/L, (hy-sy)/L
        d.line([hx, hy, hx+ux*w*0.75, hy+uy*w*0.75], fill=SKIN, width=int(w*0.36))


def room(d, t):
    d.rectangle([0, 900, W, H], fill=FLOOR)
    for x in range(0, W, 180): d.line([x, 900, x, H], fill=BOARD, width=4)
    # 왼쪽 뒤 작은 트리
    d.rectangle([92, 820, 116, 900], fill=(196, 170, 150))
    d.polygon([(104, 430), (30, 620), (178, 620)], fill=TREE)
    d.polygon([(104, 540), (14, 830), (194, 830)], fill=TREE_D)
    for i, (x, y) in enumerate(((84, 600), (130, 650), (60, 760), (150, 780), (104, 700))):
        on = (int(t*2)+i) % 4 != 0
        d.ellipse([x-9, y-9, x+9, y+9], fill=LIGHTS[i % 4] if on else (230, 230, 230))
    d.polygon([(104, 400), (114, 424), (94, 424)], fill=(246, 214, 140))


def table(d):
    d.rounded_rectangle([300, TOP, 800, TOP+34], radius=12, fill=TABLE)
    for x in (330, 770): d.rectangle([x-12, TOP+34, x+12, GY-10], fill=TABLE_D)


def gift(d, t):
    d.rectangle([440, 620, 640, TOP], fill=BOX)
    d.rectangle([440, 604, 640, 624], fill=BOX_D)            # 뚜껑 띠
    d.rectangle([KX-11, 604, KX+11, TOP], fill=RIBBON)       # 세로 리본
    d.rectangle([440, KY-11, 640, KY+11], fill=RIBBON)       # 가로 리본
    d.ellipse([KX-18, KY-18, KX+18, KY+18], fill=RIBBON)     # 매듭
    b = ease((t-B0)/(B1-B0))
    if b > 0:                                                # 나비 고리 두 개
        for s in (-1, 1):
            cx = KX+s*44*b; r = 34*b
            d.ellipse([cx-r*1.2, KY-r-6, cx+r*1.2, KY+r-6], outline=RIBBON, width=14)
        d.ellipse([KX-20, KY-20, KX+20, KY+20], fill=RIBBON)
    else:                                                    # 아직: 리본 끝 두 가닥
        d.line([KX, KY, KX-40, KY-60], fill=RIBBON, width=14)
        d.line([KX, KY, KX+46, KY-54], fill=RIBBON, width=14)


def dad(d, t):
    cx = DX
    d.rounded_rectangle([cx-98, 562, cx+98, TOP], radius=68, fill=DAD_SHIRT)
    arm(d, cx-88, 592, cx-110, 740, DAD_SHIRT)
    # 오른손: 매듭을 가리킴 → 나비 만들 때 위로 살짝
    if t < B0:
        k = ease((t-T_SLOW+0.3)/0.7)
        hx, hy = lerp(420, 470, k), lerp(740, 676, k)
        arm(d, cx+88, 592, hx, hy, DAD_SHIRT, finger=k > 0.5)
    else:
        w = math.sin((t-B0)*6)*12 if t < B1 else 0
        arm(d, cx+88, 592, 476, 640+w, DAD_SHIRT)
    face(d, cx, 476, 92, 0, 'smile')
    for on, dur in ((T_SLOW, 1.9), (T_NORM, 1.5), (T_AGAIN, 1.5)):
        speak_mark(d, cx+116, 462, t, on, on+dur)


def kid(d, t):
    cx = KCX; sh = 700
    d.rounded_rectangle([cx-66, sh, cx+66, TOP], radius=44, fill=KID_SHIRT)
    arm(d, cx+60, sh+26, cx+80, sh+66, KID_SHIRT, 34)       # 오른팔: 테이블 위에 얹음
    # 왼팔: 테이블 위 → 매듭(손가락) → 떼기
    rest = (cx-80, TOP-6); tgt = (KX+26, KY+4)
    if t < R0: k = 0
    elif t < L0: k = ease((t-R0)/(R1-R0))
    else: k = 1-ease((t-L0)/(L1-L0))
    hx, hy = lerp(rest[0], tgt[0], k), lerp(rest[1], tgt[1], k)
    arm(d, cx-60, sh+26, hx, hy, KID_SHIRT, 34, finger=k > 0.6)
    mood = 'wow' if T_SLOW+0.4 < t < R1 else 'smile'
    face(d, cx, sh-62, 70, 0, mood)


def baby(d, t):
    cx = 960
    d.polygon([(870, 990), (1060, 990), (1040, 900), (890, 900)], fill=BOUNCER)
    d.rounded_rectangle([890, 880, 1030, 950], radius=34, fill=BABY_SUIT)
    face(d, 900, 880, 40, 0, 'wow' if B0 < t < B1+0.6 else 'smile', baby=True)
    d.arc([860, 960, 1070, 1040], 20, 160, fill=(150, 140, 160), width=10)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    room(d, t)
    d.text((W/2, 64), '크리스마스이브, 선물 포장', font=FTI, fill=TXT, anchor='mm')
    dad(d, t); kid(d, t)
    table(d); gift(d, t)
    # 아빠·아이 팔이 상자 위에 보이게 다시 그림(몸통은 테이블 뒤)
    dad_arm_only(d, t); kid_arm_only(d, t)
    baby(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 200, a, min(1, max(0, (t-3.5)/0.6)))
    return im


def dad_arm_only(d, t):
    cx = DX
    if t < B0:
        k = ease((t-T_SLOW+0.3)/0.7)
        arm(d, cx+88, 592, lerp(420, 470, k), lerp(740, 676, k), DAD_SHIRT, finger=k > 0.5)
    else:
        w = math.sin((t-B0)*6)*12 if t < B1 else 0
        arm(d, cx+88, 592, 476, 640+w, DAD_SHIRT)


def kid_arm_only(d, t):
    cx = KCX; sh = 700
    rest = (cx-80, TOP-6); tgt = (KX+26, KY+4)
    if t < R0: k = 0
    elif t < L0: k = ease((t-R0)/(R1-R0))
    else: k = 1-ease((t-L0)/(L1-L0))
    arm(d, cx-60, sh+26, lerp(rest[0], tgt[0], k), lerp(rest[1], tgt[1], k), KID_SHIRT, 34, finger=k > 0.6)


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('put_your_finger_here', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 4.2, 9.2, 14.8))
