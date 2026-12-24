"""appa say: "Say cheese!"(크리스마스 아침, 거실 소파에서 가족사진). 한 장면 안에서만:
아빠가 왼쪽에 서서 휴대폰을 들고 말한다(천천히 한 번, 보통 속도로 한 번).
엄마는 둘째를 안고 첫째와 소파에 앉아 있다가 첫째가 엄마 쪽으로 붙어 앉고(행동이 끝날 때 한 번 더),
엄마가 "Cheese!"로 대답한 뒤 휴대폰이 부드럽게 반짝(찰칵). 아이 목소리는 합성하지 않는다.
마지막 3초 이상 멈춤. 팔은 몸 크기에 맞게 짧게.
사용: python3 example_say_say_cheese_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 238, 246); FLOOR = (228, 216, 200); BOARD = (236, 226, 212)
DAD_SHIRT = (160, 200, 170); MOM_SHIRT = (232, 190, 200); KID_SHIRT = (246, 214, 140); BABY_SUIT = (214, 232, 244)
PANTS = (150, 170, 210); HAIR = (120, 96, 82); MOUTH = (200, 110, 118)
SOFA = (196, 208, 232); SOFA_D = (176, 190, 220); PHONE = (110, 106, 124); SCREEN = (214, 232, 244)
WIN = (226, 236, 246); SNOW = (255, 255, 255)

EN, KO = 'Say cheese!', '치즈 해 봐!'
T_SLOW, T_NORM, T_AGAIN, T_MOM = 2.3, 4.7, 8.7, 10.3
M0, M1 = 6.4, 8.4          # 첫째가 엄마 쪽으로 붙어 앉기
FLASH = 11.4
TOTAL = 15.2
GY = 1000
SEAT = 820                 # 소파 앉는 면


def lerp(a, b, k): return a+(b-a)*k


def grin(d, cx, cy, r):
    """'치즈' 하는 입: 옆으로 넓은 웃음."""
    my = cy+r*0.50
    d.chord([cx-r*0.34, my-r*0.22, cx+r*0.34, my+r*0.24], 0, 180, fill=MOUTH)
    d.chord([cx-r*0.30, my-r*0.18, cx+r*0.30, my+r*0.06], 0, 180, fill=(255, 255, 255))


def room(d, t):
    d.rectangle([0, 900, W, H], fill=FLOOR)
    for x in range(0, W, 180): d.line([x, 900, x, H], fill=BOARD, width=4)
    # 뒤쪽 창: 눈이 천천히 내림
    d.rounded_rectangle([600, 300, 960, 560], radius=18, fill=WIN, outline=(214, 208, 226), width=10)
    d.line([780, 300, 780, 560], fill=(214, 208, 226), width=8)
    for i in range(10):
        x = 620+(i*37) % 330; y = 310+((t*40+i*53) % 240)
        d.ellipse([x-6, y-6, x+6, y+6], fill=SNOW)


def sofa(d):
    d.rounded_rectangle([470, 600, 1040, 840], radius=50, fill=SOFA)          # 등받이
    d.rounded_rectangle([450, SEAT-20, 1060, 920], radius=40, fill=SOFA_D)   # 앉는 면
    for x in (450, 1000): d.rounded_rectangle([x, 720, x+60, 920], radius=30, fill=SOFA)  # 팔걸이
    for x in (490, 1010): d.rectangle([x, 920, x+20, 960], fill=(170, 150, 136))


def sitter(d, cx, s, shirt, hr, mood, cheese):
    """앉은 사람: 몸통 + 무릎(앞으로) + 얼굴."""
    top = SEAT-200*s
    d.rounded_rectangle([cx-70*s, top, cx+70*s, SEAT+10], radius=int(46*s), fill=shirt)
    d.rounded_rectangle([cx-64*s, SEAT-30*s, cx+64*s, SEAT+40*s], radius=int(30*s), fill=PANTS)
    d.rounded_rectangle([cx-56*s, SEAT+30*s, cx-10*s, 980], radius=int(20*s), fill=PANTS)
    d.rounded_rectangle([cx+10*s, SEAT+30*s, cx+56*s, 980], radius=int(20*s), fill=PANTS)
    cy = top-hr+14*s
    face(d, cx, cy, hr, 0, mood)
    if cheese: grin(d, cx, cy, hr)
    return cy


def mom_and_baby(d, t):
    cx = 860; cheese = t > T_MOM-0.1
    cy0 = SEAT-200-74+14
    d.rounded_rectangle([cx-84, cy0-60, cx+84, cy0+96], radius=60, fill=HAIR)   # 엄마 긴 머리(뒤)
    cy = sitter(d, cx, 1.0, MOM_SHIRT, 74, 'smile', cheese)
    # 둘째: 엄마 품(가슴 앞)에 안김
    bx, by = cx-6, SEAT-84
    d.rounded_rectangle([bx-60, by-20, bx+60, by+60], radius=40, fill=BABY_SUIT)
    face(d, bx-4, by-46, 42, 0, 'wow' if FLASH-0.2 < t < FLASH+1.2 else 'smile', baby=True)
    # 엄마 두 팔: 아기를 감싸는 짧은 팔
    for sx in (-1, 1):
        d.line([cx+sx*64, SEAT-170, bx+sx*40, by+44], fill=MOM_SHIRT, width=34)
        d.ellipse([bx+sx*40-18, by+44-18, bx+sx*40+18, by+44+18], fill=SKIN)
    for on, dur in ((T_MOM, 0.9),):
        speak_mark(d, cx+100, cy-10, t, on, on+dur)


def kid(d, t):
    k = ease((t-M0)/(M1-M0))
    cx = lerp(600, 680, k)
    bounce = 0 if t > M0 else 8*abs(math.sin(t*3))
    cheese = t > T_MOM-0.1
    top = SEAT-150-bounce
    d.rounded_rectangle([cx-54, top, cx+54, SEAT+10], radius=36, fill=KID_SHIRT)
    d.rounded_rectangle([cx-48, SEAT-24, cx+48, SEAT+30], radius=24, fill=PANTS)
    d.rounded_rectangle([cx-42, SEAT+20, cx-8, 950], radius=16, fill=PANTS)
    d.rounded_rectangle([cx+8, SEAT+20, cx+42, 950], radius=16, fill=PANTS)
    cy = top-60+10
    face(d, cx, cy, 64, 0, 'wow' if T_SLOW+0.3 < t < M0 else 'smile')
    if cheese: grin(d, cx, cy, 64)
    # 브이 손(작게): 행동이 끝난 뒤 머리 옆
    if t > M1:
        hx, hy = cx-74, cy+30
        d.line([cx-50, top+30, hx, hy], fill=KID_SHIRT, width=26)
        d.ellipse([hx-15, hy-15, hx+15, hy+15], fill=SKIN)
        d.line([hx-4, hy-10, hx-12, hy-38], fill=SKIN, width=9)
        d.line([hx+4, hy-10, hx+10, hy-38], fill=SKIN, width=9)


def dad(d, t):
    cx = 240; s = 1.0
    leg, torso = 150, 200
    hip = GY-leg; sh = hip-torso
    for dx in (-32, 32):
        d.rounded_rectangle([cx+dx-24, hip-10, cx+dx+24, GY], radius=20, fill=PANTS)
        d.ellipse([cx+dx-30, GY-18, cx+dx+30, GY+8], fill=SKIN)
    d.rounded_rectangle([cx-80, sh, cx+80, hip+20], radius=50, fill=DAD_SHIRT)
    hy = sh-90
    face(d, cx, hy, 86, 0, 'smile')
    # 휴대폰: 가슴 앞에서 오른쪽(가족 쪽)으로 들고 있음
    up = ease((t-1.0)/0.8)
    px, py = cx+110, lerp(sh+150, sh+60, up)
    d.line([cx+66, sh+36, px-8, py+26], fill=DAD_SHIRT, width=40)
    d.ellipse([cx+46, sh+16, cx+86, sh+56], fill=DAD_SHIRT)
    d.rounded_rectangle([px-26, py-50, px+26, py+50], radius=10, fill=PHONE)
    d.rounded_rectangle([px-18, py-40, px+18, py+40], radius=6, fill=SCREEN)
    d.ellipse([px-22, py+16, px+2, py+40], fill=SKIN)                 # 손
    f = max(0, 1-abs(t-FLASH)/0.35)
    if f > 0:                                                          # 부드러운 반짝
        r = 40+50*f
        d.ellipse([px+20-r*0.5, py-30-r*0.5, px+20+r*0.5, py-30+r*0.5], outline=(246, 214, 140), width=8)
    for on, dur in ((T_SLOW, 1.6), (T_NORM, 1.1), (T_AGAIN, 1.1)):
        speak_mark(d, cx+110, hy-40, t, on, on+dur)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    room(d, t)
    d.text((W/2, 64), '크리스마스 아침, 가족사진', font=FTI, fill=TXT, anchor='mm')
    sofa(d)
    kid(d, t); mom_and_baby(d, t)
    dad(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 190, a, min(1, max(0, (t-3.4)/0.6)))
    f = max(0, 1-abs(t-FLASH)/0.3)
    if f > 0:
        im = Image.blend(im, Image.new('RGB', im.size, (255, 252, 240)), 0.22*f)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_MOM, tts('Cheese!', MOM, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('say_cheese', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 4.0, 9.0, 11.4))
