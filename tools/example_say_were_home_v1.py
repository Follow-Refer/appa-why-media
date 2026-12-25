"""appa say: "We're home!"(현관, 외출하고 돌아온 순간). 한 장면 안에서만:
현관문이 열리고 아빠(아기띠에 둘째)와 첫째가 들어온다. 아빠가 말한다(천천히 한 번, 보통 속도로 한 번).
첫째가 신발을 벗어 놓고 마루로 올라서면(행동이 끝날 때) 아빠가 한 번 더,
왼쪽에서 마중 나온 엄마가 "Welcome home!"으로 대답한다. 아이 목소리는 합성하지 않는다.
마지막 3초 이상 멈춤. 팔은 몸 크기에 맞게 짧게.
사용: python3 example_say_were_home_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 238, 246); FLOOR = (228, 216, 200); BOARD = (236, 226, 212)
TILE = (214, 206, 214); TILE_L = (200, 192, 204)
DOOR = (196, 214, 236); DOOR_D = (170, 192, 222); OUTSIDE = (250, 240, 214)
DAD_SHIRT = (160, 200, 170); MOM_SHIRT = (232, 190, 200); KID_SHIRT = (246, 214, 140); KID_COAT = (240, 176, 150)
BABY_SUIT = (214, 232, 244); CARRIER = (140, 160, 210); PANTS = (150, 170, 210); HAIR = (120, 96, 82)
SHOE = (232, 150, 120); SHOE_D = (214, 128, 100)

EN, KO = "We're home!", '집에 왔다!'
T_SLOW, T_NORM, T_AGAIN, T_MOM = 2.4, 5.2, 9.8, 11.3
S0, S1 = 6.8, 9.2           # 첫째: 신발 벗고 마루로 올라서기
TOTAL = 15.6
STEP = 860                  # 마루 높이(현관 바닥보다 위)
GY_LOW = 960                # 현관 바닥


def lerp(a, b, k): return a+(b-a)*k


def room(d, t):
    # 마루(왼쪽~가운데) + 현관 바닥(오른쪽 아래, 한 칸 낮음)
    d.rectangle([0, STEP, W, H], fill=FLOOR)
    for x in range(0, 560, 180): d.line([x, STEP, x, H], fill=BOARD, width=4)
    d.rectangle([560, STEP, W, H], fill=TILE)
    d.rectangle([560, STEP, W, STEP+20], fill=TILE_L)            # 턱
    # 문: 오른쪽 벽, 천천히 열림(문짝이 얇아지며 밖의 밝은 빛)
    op = ease(t/0.8)
    d.rounded_rectangle([780, 360, 1040, STEP+4], radius=18, fill=OUTSIDE)
    dw = lerp(260, 40, op)
    d.rounded_rectangle([1040-dw, 360, 1040, STEP+4], radius=16, fill=DOOR)
    if dw > 90: d.ellipse([1040-dw+24, 600, 1040-dw+52, 628], fill=DOOR_D)
    d.rounded_rectangle([770, 350, 1050, 368], radius=8, fill=DOOR_D)


def shoe(d, x, y, s=0.7):
    d.rounded_rectangle([x-46*s, y-24*s, x+46*s, y+20*s], radius=int(20*s), fill=SHOE)
    d.rounded_rectangle([x-46*s, y+8*s, x+46*s, y+22*s], radius=int(7*s), fill=SHOE_D)


def mom(d, t):
    cx = 190; gy = STEP+90
    walk = ease((t-0.8)/1.4)
    cx = lerp(120, 200, walk)
    leg, torso = 150, 200
    hip = gy-leg; sh = hip-torso; hy = sh-84
    d.rounded_rectangle([cx-84, hy-60, cx+84, hy+96], radius=60, fill=HAIR)   # 긴 머리(뒤)
    for dx in (-30, 30):
        d.rounded_rectangle([cx+dx-24, hip-10, cx+dx+24, gy], radius=20, fill=PANTS)
        d.ellipse([cx+dx-28, gy-16, cx+dx+28, gy+8], fill=SKIN)
    d.rounded_rectangle([cx-78, sh, cx+78, hip+20], radius=50, fill=MOM_SHIRT)
    # 짧은 팔: 대답할 때 한 손을 살짝 들어 흔듦
    wave = t > T_MOM-0.2
    d.rounded_rectangle([cx-102, sh+20, cx-58, sh+170], radius=22, fill=MOM_SHIRT)
    d.ellipse([cx-102, sh+150, cx-58, sh+194], fill=SKIN)
    if wave:
        a = 0.25*math.sin((t-T_MOM)*7)
        hx, hy2 = cx+120+20*a, sh-6
        d.line([cx+60, sh+40, hx, hy2+30], fill=MOM_SHIRT, width=40)
        d.ellipse([hx-22, hy2-2, hx+22, hy2+42], fill=SKIN)
    else:
        d.rounded_rectangle([cx+58, sh+20, cx+102, sh+170], radius=22, fill=MOM_SHIRT)
        d.ellipse([cx+58, sh+150, cx+102, sh+194], fill=SKIN)
    face(d, cx, hy, 74, 0, 'smile')
    speak_mark(d, cx+96, hy-20, t, T_MOM, T_MOM+1.0)


def dad(d, t):
    # 문에서 들어와 현관 바닥에 섬
    k = ease((t-1.0)/1.4)
    cx = lerp(990, 800, k); gy = GY_LOW
    leg, torso = 150, 200
    hip = gy-leg; sh = hip-torso; hy = sh-90
    for dx in (-32, 32):
        d.rounded_rectangle([cx+dx-24, hip-10, cx+dx+24, gy], radius=20, fill=PANTS)
        d.ellipse([cx+dx-30, gy-18, cx+dx+30, gy+8], fill=SHOE)
    d.rounded_rectangle([cx-82, sh, cx+82, hip+20], radius=50, fill=DAD_SHIRT)
    # 아기띠 + 둘째(가슴 앞, 얼굴이 밖을 봄)
    bx, by = cx, sh+124
    d.line([cx-60, sh+6, cx-48, by+40], fill=CARRIER, width=16)
    d.line([cx+60, sh+6, cx+48, by+40], fill=CARRIER, width=16)
    d.rounded_rectangle([bx-60, by-20, bx+60, by+96], radius=36, fill=CARRIER)
    d.rounded_rectangle([bx-46, by-34, bx+46, by+20], radius=24, fill=BABY_SUIT)
    face(d, bx, by-70, 42, 0, 'wow' if T_MOM-0.1 < t < T_MOM+1.4 else 'smile', baby=True)
    # 짧은 팔: 아기 아래를 받침
    for sx in (-1, 1):
        d.line([cx+sx*74, sh+40, bx+sx*50, by+86], fill=DAD_SHIRT, width=36)
        d.ellipse([bx+sx*50-18, by+86-18, bx+sx*50+18, by+86+18], fill=SKIN)
    face(d, cx, hy, 86, 0, 'smile')
    for on, dur in ((T_SLOW, 1.4), (T_NORM, 1.0), (T_AGAIN, 1.0)):
        speak_mark(d, cx-110, hy-30, t, on, on+dur)


def kid(d, t):
    walk = ease((t-0.5)/1.5)
    up = ease((t-S0-1.0)/(S1-S0-1.0))          # 마루로 올라서기
    cx = lerp(820, 610, walk); cx = lerp(cx, 470, up)
    gy = lerp(GY_LOW, STEP+70, up)
    bounce = 10*math.sin(math.pi*up)
    gy -= bounce
    leg, torso = 100, 140
    hip = gy-leg; sh = hip-torso
    shoes_off = ease((t-S0)/1.0)
    for dx in (-22, 22):
        d.rounded_rectangle([cx+dx-17, hip-8, cx+dx+17, gy], radius=14, fill=PANTS)
        d.ellipse([cx+dx-21, gy-12, cx+dx+21, gy+6], fill=SHOE if shoes_off < 0.5 else SKIN)
    d.rounded_rectangle([cx-56, sh, cx+56, hip+14], radius=36, fill=KID_COAT)
    for sx in (-1, 1):
        d.rounded_rectangle([cx+sx*56-15, sh+14, cx+sx*56+15, sh+110], radius=15, fill=KID_COAT)
        d.ellipse([cx+sx*56-15, sh+98, cx+sx*56+15, sh+128], fill=SKIN)
    face(d, cx, sh-58, 62, 0, 'wow' if T_SLOW+0.2 < t < S0 else 'smile')
    # 벗어 놓은 신발: 현관 바닥에 가지런히
    if shoes_off >= 0.5:
        a = min(1, (shoes_off-0.5)*2)
        for j in range(2): shoe(d, 600+70*j, GY_LOW+50+8*(1-a))


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    room(d, t)
    d.text((W/2, 64), '현관, 집에 들어온 순간', font=FTI, fill=TXT, anchor='mm')
    mom(d, t); dad(d, t); kid(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 190, a, min(1, max(0, (t-3.6)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_MOM, tts('Welcome home!', MOM, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('were_home', scene, TOTAL, clips, out, preview=pv, preview_times=(1.0, 4.2, 8.0, 11.8))
