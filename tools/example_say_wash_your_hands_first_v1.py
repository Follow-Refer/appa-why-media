"""appa say: "Wash your hands first."(하원하고 집에 오자마자). 한 장면 안에서만: 첫째가 바운서에 누운 동생한테
다가가려는 순간 왼쪽의 아빠가 세면대 쪽을 가리키며 말하고, 첫째가 오른쪽 세면대로 걸어가 비누 거품을 내며 손을 씻는다.
소리: 아빠 목소리로 천천히 → 보통 속도 → (세면대에 닿으면) 한 번 더. 아이 목소리는 합성하지 않는다. 마지막 3초 멈춤.
사용: python3 example_say_wash_your_hands_first_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
import say
say.FEN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 76, index=1)   # 문장이 길어 카드 글씨를 줄임
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 234, 244); FLOOR = (232, 222, 210); TRIM = (214, 204, 222)
DAD_SHIRT = (160, 200, 170); KID_SHIRT = (246, 214, 140); PANTS = (150, 170, 210)
BOUNCER = (214, 196, 232); BOUNCER_D = (190, 170, 214); BLANKET = (250, 236, 206)
SINK = (250, 250, 252); SINK_D = (200, 206, 222); CAB = (206, 222, 236); TAP = (176, 184, 204)
WATER = (170, 210, 240); BUB = (255, 255, 255); BUB_O = (190, 214, 240); SOAP = (244, 190, 200)

EN, KO = 'Wash your hands first.', '손부터 씻자'
T_SLOW, T_NORM, T_AGAIN = 2.2, 5.0, 9.0
W0, W1 = 6.7, 8.7            # 첫째가 세면대로 걸어가는 시간
B1 = 11.3                    # 거품이 다 커지는 시각(이후 멈춤)
TOTAL = 14.5
DX = 190                     # 아빠
BX = 400                     # 바운서(둘째)
K0, K1 = 560, 770            # 첫째 x: 처음(동생 쪽으로) → 세면대 옆
SX = 920                     # 세면대 가운데
GY = 1000                    # 발 높이
TOP = 760                    # 세면대 윗면


def backdrop(d):
    d.rectangle([0, 0, W, 880], fill=WALL)
    d.rectangle([0, 860, W, 880], fill=TRIM)
    d.rectangle([0, 880, W, H], fill=FLOOR)
    d.rounded_rectangle([300, 330, 520, 560], radius=18, fill=(222, 236, 246), outline=TRIM, width=8)   # 창문
    d.line([410, 330, 410, 560], fill=TRIM, width=6)
    # 세면대(오른쪽): 수납장 + 세면대 + 수도꼭지 + 거울 + 비누
    d.rounded_rectangle([SX-150, 450, SX+150, 560], radius=24, fill=(226, 238, 248), outline=TRIM, width=6)  # 거울
    d.rounded_rectangle([SX-150, TOP+20, SX+150, 880], radius=14, fill=CAB)
    d.rounded_rectangle([SX-170, TOP-6, SX+170, TOP+34], radius=16, fill=SINK, outline=SINK_D, width=4)
    d.rounded_rectangle([SX+6, 712, SX+24, TOP], radius=6, fill=TAP)
    d.rounded_rectangle([SX-40, 706, SX+24, 724], radius=8, fill=TAP)
    d.rounded_rectangle([SX+70, 712, SX+112, TOP-4], radius=10, fill=SOAP)       # 비누 통
    d.rectangle([SX+84, 698, SX+98, 714], fill=TAP)


def arm(d, sx, sy, hx, hy, col, w=40):
    d.line([sx, sy, hx, hy], fill=col, width=w)
    d.ellipse([sx-w/2, sy-w/2, sx+w/2, sy+w/2], fill=col)
    d.ellipse([hx-23, hy-22, hx+23, hy+22], fill=SKIN)


def dad(d, t):
    cx = DX
    for dx in (-36, 36):
        d.rounded_rectangle([cx+dx-28, 740, cx+dx+28, GY], radius=26, fill=PANTS)
        d.ellipse([cx+dx-32, GY-20, cx+dx+32, GY+12], fill=SKIN)
    d.rounded_rectangle([cx-100, 500, cx+100, 760], radius=70, fill=DAD_SHIRT)
    arm(d, cx-90, 530, cx-118, 700, DAD_SHIRT)                              # 왼팔: 몸 옆
    k = ease((t-T_SLOW)/0.7)*(1-ease((t-W1)/0.8))                          # 오른팔: 세면대 쪽을 가리켰다가 내림
    arm(d, cx+90, 530, cx+118+40*k, 700-110*k, DAD_SHIRT)
    face(d, cx, 410, 96, 0, mood='smile')
    for on, dur in ((T_SLOW, 1.9), (T_NORM, 1.4), (T_AGAIN, 1.4)):
        if on <= t <= on+dur:
            for j in range(3):
                r = 18+j*16+6*math.sin((t-on)*8-j)
                d.arc([cx+126-r, 410-r, cx+126+r, 410+r], -40, 40, fill=(232, 150, 120), width=6)


def bouncer(d):
    cx = BX
    d.ellipse([cx-150, 950, cx+150, 990], fill=BOUNCER_D)                    # 받침
    d.line([cx-110, 970, cx-70, 900], fill=BOUNCER_D, width=12); d.line([cx+110, 970, cx+70, 900], fill=BOUNCER_D, width=12)
    d.rounded_rectangle([cx-140, 820, cx+140, 930], radius=55, fill=BOUNCER)
    d.rounded_rectangle([cx-70, 850, cx+110, 915], radius=32, fill=BLANKET)  # 아기 몸(담요)
    face(d, cx-95, 850, 44, 0, mood='smile', baby=True)


def kid(d, t):
    p = ease((t-W0)/(W1-W0)); cx = K0+(K1-K0)*p
    walking = W0 < t < W1
    lean = 0 if t > 2.0 else -14*ease(t/1.5)                                # 처음엔 동생 쪽으로 몸을 살짝
    bob = -6*abs(math.sin((t-W0)*math.pi*2.2)) if walking else 0
    s = 0.95; hip = GY-130*s; sh = hip-170*s+bob
    for j, dx in enumerate((-28, 28)):
        lift = (8*math.sin((t-W0)*math.pi*2.2+j*math.pi)) if walking else 0
        d.rounded_rectangle([cx+dx-21, hip-10, cx+dx+21, GY-max(0, lift)], radius=19, fill=PANTS)
        d.ellipse([cx+dx-27, GY-18-max(0, lift), cx+dx+27, GY+8-max(0, lift)], fill=SKIN)
    d.rounded_rectangle([cx-68+lean, sh, cx+68+lean, hip+17], radius=44, fill=KID_SHIRT)
    if t >= W1:                                                             # 두 손: 수도꼭지 아래에서 비비기
        rub = 8*math.sin((t-W1)*12) if t < B1 else 0
        hx, hy = SX-14, 742
        arm(d, cx+56, sh+28, hx+14+rub, hy+4, KID_SHIRT, 34)
        arm(d, cx+40, sh+44, hx-14-rub, hy+10, KID_SHIRT, 34)
    else:
        arm(d, cx-68+lean, sh+26, cx-80+lean*2, sh+136, KID_SHIRT, 34)
        arm(d, cx+68+lean, sh+26, cx+80, sh+136, KID_SHIRT, 34)
    look = 'wow' if T_SLOW-0.2 < t < 4.0 else 'smile'
    face(d, cx+lean, sh-66+8, 74, 0, mood=look)


def water_bubbles(d, t):
    if t < W1: return
    hx, hy = SX-14, 742
    if t < B1:                                                              # 물줄기(멈춤 구간 전까지)
        d.rounded_rectangle([SX-34, 722, SX-22, hy-12], radius=6, fill=WATER)
    g = ease((t-W1-0.3)/(B1-W1-0.3))
    spots = [(-40, -6, 16), (30, -14, 14), (-8, -30, 18), (46, 8, 12), (-52, 14, 12), (12, 16, 14), (-26, -46, 10), (40, -38, 11)]
    for i, (dx, dy, r) in enumerate(spots):
        k = max(0, min(1, g*len(spots)-i))
        if k <= 0: continue
        rr = r*k; x = hx+dx; y = hy+dy
        d.ellipse([x-rr, y-rr, x+rr, y+rr], fill=BUB, outline=BUB_O, width=3)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    backdrop(d)
    d.text((W/2, 70), '하원하고 집에 오자마자', font=FTI, fill=TXT, anchor='mm')
    bouncer(d); dad(d, t); kid(d, t); water_bubbles(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 200, a, min(1, max(0, (t-3.6)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('wash_hands', scene, TOTAL, clips, out, preview=pv, preview_times=(1.0, 5.5, 8.0, 13.5))
