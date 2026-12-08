"""appa say: "Can you find the milk?"(마트, 우유 칸 앞). 한 장면 안에서만: 아빠가 둘째를 아기띠에 안고 카트를 잡고 있고,
첫째가 우유 칸으로 가서 작은 우유를 찾아 카트에 넣는다.
천천히 한 번 → 첫째가 우유 칸으로 걸어갈 때 보통 속도로 → 우유 칸 앞에서 찾을 때 한 번 더 → 집어서 카트에 쏙.
마지막 3초 이상 멈춤. 아이 목소리는 합성하지 않는다. 팔 길이는 고정(각도만 바뀜).
사용: python3 example_say_find_the_milk_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face
import say
say.FEN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 76, index=1)   # 긴 문장이라 카드 글자를 조금 작게

SKIN = (250, 226, 200); WALL = (242, 238, 230); FLOOR = (222, 214, 200); TILE = (232, 226, 214)
DAD_SHIRT = (160, 190, 170); PANTS = (150, 170, 210); KID_SHIRT = (246, 200, 150); KID_PANTS = (196, 208, 232)
CARRIER = (236, 196, 204); CARRIER_D = (220, 176, 188)
FRIDGE = (196, 214, 236); FRIDGE_IN = (236, 244, 250); SHELF = (170, 192, 222)
MILK = (255, 255, 255); MILK_TOP = (140, 160, 210); OJ = (246, 214, 140); YOG = (250, 206, 196)
CART = (150, 156, 170); CART_L = (190, 196, 208)

EN, KO = 'Can you find the milk?', '우유 좀 찾아 줄래?'
T_SLOW, T_NORM, T_AGAIN = 2.2, 5.0, 7.6
TOTAL = 15.5
GY = 1000
DX = 190                                   # 아빠
KLEG, KTORSO, KR = 120, 150, 58            # 첫째
KARM = 100
PICK = (800, 662)                          # 집을 우유(가운데 칸)
DROP = (478, 735)                          # 카트 안


def lerp(a, b, k): return a+(b-a)*k


def kid_x(t):
    if t < 3.6: return 620
    if t < 5.8: return lerp(620, 760, ease((t-3.6)/2.2))
    if t < 9.0: return 760
    if t < 10.6: return lerp(760, 620, ease((t-9.0)/1.6))
    return 620


def walking(t): return 3.6 < t < 5.8 or 9.0 < t < 10.6


def carton(d, x, y, s=1.0):
    """작은 우유팩. (x, y)는 바닥 가운데."""
    w, h = 26*s, 64*s
    d.rectangle([x-w, y-h, x+w, y], fill=MILK, outline=(210, 214, 226), width=3)
    d.polygon([(x-w, y-h), (x, y-h-20*s), (x+w, y-h)], fill=MILK_TOP)
    d.rectangle([x-w, y-h*0.62, x+w, y-h*0.38], fill=MILK_TOP)


def fridge(d, t):
    d.rounded_rectangle([680, 400, 1060, 920], radius=26, fill=FRIDGE)
    d.rectangle([706, 430, 1034, 900], fill=FRIDGE_IN)
    for y in (560, 700, 840): d.rectangle([706, y, 1034, y+10], fill=SHELF)
    for x in (760, 840, 920, 1000):                     # 윗칸: 큰 우유
        d.rectangle([x-30, 470, x+30, 560], fill=MILK, outline=(210, 214, 226), width=3)
        d.polygon([(x-30, 470), (x, 448), (x+30, 470)], fill=MILK_TOP)
        d.rectangle([x-30, 500, x+30, 522], fill=MILK_TOP)
    for x in (740, 860, 920, 980):                      # 가운데 칸: 작은 우유(800 자리는 첫째가 집음)
        carton(d, x, 700)
    if t < 8.4: carton(d, PICK[0], 700)
    for x in (750, 820, 890, 960):                      # 아래칸: 요구르트·주스
        d.rounded_rectangle([x-24, 790, x+24, 840], radius=10, fill=YOG if x % 140 == 50 else OJ)
    if 7.9 < t < 8.5:                                    # 찾았다 반짝
        a = (t-7.9)/0.6; r = 40+20*a
        for k in range(4):
            ang = k*math.pi/2+0.4
            d.line([PICK[0]+r*0.6*math.cos(ang), 650+r*0.6*math.sin(ang), PICK[0]+r*math.cos(ang), 650+r*math.sin(ang)], fill=(246, 200, 120), width=6)


def cart(d, t):
    d.polygon([(300, 720), (560, 720), (530, 870), (330, 870)], fill=CART_L)
    for x in range(330, 551, 44): d.line([x, 722, x-6+((x-330)*0.0), 868], fill=CART, width=4)
    for y in (760, 810): d.line([312, y, 548, y], fill=CART, width=4)
    d.polygon([(300, 720), (560, 720), (530, 870), (330, 870)], outline=CART, width=6)
    d.line([300, 720, 282, 700], fill=CART, width=10)                 # 손잡이
    d.line([340, 870, 340, 970], fill=CART, width=8); d.line([520, 870, 520, 970], fill=CART, width=8)
    d.line([330, 930, 530, 930], fill=CART, width=6)
    for x in (340, 520): d.ellipse([x-18, 966, x+18, 1002], fill=(120, 126, 140))
    # 이미 담은 것: 빵·사과
    d.rounded_rectangle([322, 680, 400, 730], radius=22, fill=(232, 196, 150))
    d.ellipse([404, 686, 444, 726], fill=(232, 150, 120))
    if t >= 11.2: carton(d, DROP[0], DROP[1])


def dad(d, t):
    x = DX
    for dx in (-34, 34):
        d.rounded_rectangle([x+dx-28, 830, x+dx+28, GY], radius=24, fill=PANTS)
        d.ellipse([x+dx-34, GY-20, x+dx+34, GY+10], fill=(120, 126, 140))
    d.rounded_rectangle([x-96, 590, x+96, 860], radius=66, fill=DAD_SHIRT)
    # 카트 손잡이를 잡은 팔(짧게)
    d.line([x+70, 640, 270, 700], fill=DAD_SHIRT, width=40)
    d.ellipse([256, 682, 296, 722], fill=SKIN)
    # 아기띠 + 둘째
    d.rounded_rectangle([x-62, 650, x+62, 790], radius=40, fill=CARRIER)
    d.line([x-70, 600, x-50, 660], fill=CARRIER_D, width=14); d.line([x+70, 600, x+50, 660], fill=CARRIER_D, width=14)
    face(d, x, 640, 42, 0, 'wow' if 8.0 < t < 9.5 else 'smile', baby=True)
    face(d, x, 506, 84, 0, 'smile')
    for on, dur in ((T_SLOW, 1.8), (T_NORM, 1.3), (T_AGAIN, 1.3)):
        speak_mark(d, x+112, 500, t, on, on+dur)


def kid(d, t):
    x = kid_x(t)
    hip = GY-KLEG; sh = hip-KTORSO; hy = sh-KR+8
    step = math.sin(t*9)*10 if walking(t) else 0
    for i, dx in enumerate((-24, 24)):
        lift = step if i == 0 else -step
        d.rounded_rectangle([x+dx-20, hip-10, x+dx+20, GY-max(0, lift)], radius=18, fill=KID_PANTS)
        d.ellipse([x+dx-26, GY-16-max(0, lift), x+dx+26, GY+8-max(0, lift)], fill=SKIN)
    d.rounded_rectangle([x-62, sh, x+62, hip+14], radius=40, fill=KID_SHIRT)
    # 팔: 7.9~8.4 오른팔을 우유 쪽으로 올림, 8.4~11.2 우유를 들고 앞으로, 10.6~11.2 카트에 넣기
    reach = ease((t-7.6)/0.5)*(1-ease((t-8.4)/0.4))
    hold = 8.4 <= t < 11.2
    for s in (-1, 1):
        sx, sy = x+s*54, sh+22
        if s == 1 and reach > 0:
            ang = lerp(0.15, 2.2, reach)                       # 0=아래, 2.2=비스듬히 위
        elif hold and s == -1:
            ang = 0.9 if t < 10.6 else lerp(0.9, 1.5, ease((t-10.6)/0.4))
        else:
            ang = 0.15
        hx, hy = sx+s*KARM*math.sin(ang), sy+KARM*math.cos(ang)
        d.line([sx, sy, hx, hy], fill=KID_SHIRT, width=30)
        d.ellipse([hx-17, hy-17, hx+17, hy+17], fill=SKIN)
        if hold and s == -1: carton(d, hx, hy+26, 0.9)
    mood = 'wow' if 7.9 < t < 9.2 else 'smile'
    face(d, x, hy_of(t), KR, 0, mood)


def hy_of(t): return GY-KLEG-KTORSO-KR+8


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    d.rectangle([0, 920, W, H], fill=FLOOR)
    for x in range(0, W, 150): d.line([x, 920, x, H], fill=TILE, width=4)
    d.text((W/2, 70), '마트, 우유 칸 앞', font=FTI, fill=TXT, anchor='mm')
    fridge(d, t); cart(d, t); dad(d, t); kid(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 220, a, min(1, max(0, (t-3.6)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    if '--frames' in sys.argv:
        for tt in (1.0, 4.6, 7.0, 8.2, 9.0, 9.8, 10.9, 12.0): scene(tt).resize((540, 540)).save(f'{out}_{tt}.png')
        sys.exit()
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('find_milk', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 5.0, 8.2, 12.5))
