"""appa say: "Stay close."(마트, 과자 코너 통로). 한 장면 안에서만: 아빠가 둘째를 아기띠에 안고 카트를 잡고 있고,
첫째가 과자 선반 쪽으로 먼저 뛰어간다. 아빠가 천천히 말하면 첫째가 멈춰 돌아보고, 보통 속도로 한 번 더 말하면
카트 쪽으로 걸어 돌아온다. 첫째 손이 카트에 닿으면(행동이 끝날 때) 한 번 더, 이어서 아빠가 "Thank you."
마지막 3초 이상 멈춤. 아이 목소리는 합성하지 않는다. 팔 길이는 고정(각도만 바뀜).
사용: python3 example_say_stay_close_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 238, 246); FLOOR = (224, 218, 208); TILE = (234, 228, 218)
DAD_SHIRT = (160, 190, 170); PANTS = (150, 170, 210); KID_SHIRT = (246, 200, 150); KID_PANTS = (196, 208, 232)
CARRIER = (214, 232, 244); CARRIER_D = (186, 208, 228)
SHELF = (214, 204, 228); SHELF_D = (190, 180, 208)
GOODS = [(246, 214, 140), (250, 206, 196), (196, 224, 200), (214, 232, 244), (240, 196, 200), (232, 220, 180)]
CART = (150, 156, 170); CART_L = (200, 204, 216)

EN, KO = 'Stay close.', '가까이 있어'
T_SLOW, T_NORM, T_AGAIN, T_THX = 2.3, 4.9, 9.0, 10.9
TOTAL = 16.0
GY = 1000
DX = 190
KLEG, KTORSO, KR = 120, 150, 58
KARM = 100
X0, XF = 640, 900                      # 첫째: 카트 옆 → 선반 앞
GRIP = (566, 732)                      # 첫째가 잡는 카트 앞쪽 모서리


def lerp(a, b, k): return a+(b-a)*k


def kid_x(t):
    if t < 0.3: return X0
    if t < 2.4: return lerp(X0, XF, ease((t-0.3)/2.1))
    if t < 6.4: return XF
    if t < 8.4: return lerp(XF, X0, ease((t-6.4)/2.0))
    return X0


def moving(t): return 0.3 < t < 2.4 or 6.4 < t < 8.4


def shelves(d):
    d.rounded_rectangle([700, 420, 1080, 930], radius=18, fill=SHELF)
    for y in (560, 700, 840):
        d.rectangle([700, y, 1080, y+12], fill=SHELF_D)
    i = 0
    for y0, y1 in ((470, 560), (610, 700), (760, 840)):
        x = 724
        while x < 1060:
            w = 44 + (i*17) % 26; c = GOODS[i % len(GOODS)]
            if i % 3 == 1: d.rounded_rectangle([x, y0+18, x+w, y1], radius=14, fill=c)   # 봉지
            else: d.rectangle([x, y0, x+w, y1], fill=c)                                 # 상자
            x += w+10; i += 1


def cart(d):
    d.polygon([(300, 720), (570, 720), (540, 870), (330, 870)], fill=CART_L)
    for x in range(336, 560, 44): d.line([x, 722, x-4, 868], fill=CART, width=4)
    for y in (760, 810): d.line([312, y, 556, y], fill=CART, width=4)
    d.polygon([(300, 720), (570, 720), (540, 870), (330, 870)], outline=CART, width=6)
    d.line([300, 720, 282, 700], fill=CART, width=10)
    d.line([340, 870, 340, 970], fill=CART, width=8); d.line([530, 870, 530, 970], fill=CART, width=8)
    d.line([330, 930, 540, 930], fill=CART, width=6)
    for x in (340, 530): d.ellipse([x-18, 966, x+18, 1002], fill=(120, 126, 140))
    d.rounded_rectangle([322, 680, 400, 730], radius=22, fill=(232, 196, 150))   # 빵
    d.ellipse([410, 688, 448, 726], fill=(232, 150, 120))                         # 사과


def dad(d, t):
    x = DX
    for dx in (-34, 34):
        d.rounded_rectangle([x+dx-28, 830, x+dx+28, GY], radius=24, fill=PANTS)
        d.ellipse([x+dx-34, GY-20, x+dx+34, GY+10], fill=(120, 126, 140))
    d.rounded_rectangle([x-96, 590, x+96, 860], radius=66, fill=DAD_SHIRT)
    d.line([x+70, 640, 270, 700], fill=DAD_SHIRT, width=40)
    d.ellipse([256, 682, 296, 722], fill=SKIN)
    d.rounded_rectangle([x-62, 650, x+62, 790], radius=40, fill=CARRIER)
    d.line([x-70, 600, x-50, 660], fill=CARRIER_D, width=14); d.line([x+70, 600, x+50, 660], fill=CARRIER_D, width=14)
    face(d, x, 640, 42, 0, 'smile', baby=True)
    face(d, x, 506, 84, 0, 'smile')
    for on, dur in ((T_SLOW, 1.4), (T_NORM, 1.0), (T_AGAIN, 1.0), (T_THX, 0.9)):
        speak_mark(d, x+112, 500, t, on, on+dur)


def kid(d, t):
    x = kid_x(t)
    hip = GY-KLEG; sh = hip-KTORSO; hy = sh-KR+8
    fast = 0.3 < t < 2.4
    step = math.sin(t*(13 if fast else 9))*(14 if fast else 10) if moving(t) else 0
    for i, dx in enumerate((-24, 24)):
        lift = step if i == 0 else -step
        d.rounded_rectangle([x+dx-20, hip-10, x+dx+20, GY-max(0, lift)], radius=18, fill=KID_PANTS)
        d.ellipse([x+dx-26, GY-16-max(0, lift), x+dx+26, GY+8-max(0, lift)], fill=SKIN)
    d.rounded_rectangle([x-62, sh, x+62, hip+14], radius=40, fill=KID_SHIRT)
    grip = ease((t-8.4)/0.5)                 # 왼손을 카트 모서리로
    for s in (-1, 1):
        sx, sy = x+s*54, sh+22
        ang = 0.15
        if s == -1 and grip > 0:
            ang = lerp(0.15, 1.45, grip)
        if s == 1 and fast: ang = 0.15+0.35*abs(math.sin(t*13))
        hx, hy2 = sx+s*KARM*math.sin(ang), sy+KARM*math.cos(ang)
        d.line([sx, sy, hx, hy2], fill=KID_SHIRT, width=30)
        d.ellipse([hx-17, hy2-17, hx+17, hy2+17], fill=SKIN)
    mood = 'wow' if 2.6 < t < 4.6 else 'smile'
    face(d, x, hy, KR, 0, mood)
    if 2.5 < t < 3.3:                        # 멈칫: 머리 옆 작은 표시
        a = (t-2.5)/0.8
        for k in (-1, 1):
            d.line([x+k*(KR+14), hy-KR-4, x+k*(KR+26+8*a), hy-KR-22-8*a], fill=(232, 150, 120), width=6)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    d.rectangle([0, 920, W, H], fill=FLOOR)
    for x in range(0, W, 150): d.line([x, 920, x, H], fill=TILE, width=4)
    d.text((W/2, 64), '마트, 과자 코너 통로', font=FTI, fill=TXT, anchor='mm')
    shelves(d); cart(d); dad(d, t); kid(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 210, a, min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_THX, tts('Thank you.', DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('stay_close', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 4.0, 9.2, 14.5))
