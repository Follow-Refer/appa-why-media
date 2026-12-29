"""appa say: "Oops, it's inside out."(아침, 옷 입다가). 한 장면 안에서만:
첫째가 혼자 입고 나온 스웨터가 뒤집혀 있다(옅은 안감 색, 바깥으로 나온 솔기 선, 목 앞 흰 라벨).
아빠가 말한다(천천히 한 번, 보통 속도로 한 번). 아빠 손이 라벨을 가리키고 한 번 더.
스웨터를 벗겨 아빠 손에서 뒤집으면(가로로 접혔다 펴지며 진한 색+별 무늬) 다시 입힌다.
엄마가 짧게 대답 "Much better!". 아기는 오른쪽 앞 매트에서 본다. 아이 목소리는 합성하지 않는다.
마지막 3초 이상 멈춤. 팔은 몸 크기에 맞게 짧게.
사용: python3 example_say_inside_out_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face
import say
say.FEN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 80, index=1)
FB = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 46, index=1)

SKIN = (250, 226, 200); WALL = (240, 234, 226); FLOOR = (226, 214, 236); FLOOR_D = (212, 198, 224)
DAD_SHIRT = (160, 190, 210); DAD_D = (140, 172, 194); MOM_SHIRT = (236, 196, 210); MOM_D = (222, 176, 194)
PANTS = (150, 160, 196); UNDER = (252, 250, 246)
IN_C = (214, 236, 222); IN_SEAM = (160, 196, 172)       # 뒤집힌 안감(옅은 색)
OUT_C = (120, 190, 150); OUT_D = (100, 170, 130)          # 바른 겉감(진한 색)
STAR = (252, 232, 150); MAT = (250, 230, 200); MAT_D = (236, 212, 180); BABY = (214, 226, 246); BLANK = (252, 248, 240)

EN, KO = "Oops, it's inside out.", '어이쿠, 옷이 뒤집혔네.'
T_SLOW, T_NORM = 2.2, 4.8
R0, R1 = 6.3, 7.5            # 아빠 손이 라벨로
T_AGAIN = 7.6
OFF0, FLIP0, FLIP1, ON1 = 9.4, 10.0, 11.0, 11.6
T_MOM = 12.1
TOTAL = 16.2
DX, KX, MX = 250, 530, 860
FREEZE = TOTAL-3.1


def lerp(a, b, k): return a+(b-a)*k


def arm(d, x0, y0, x1, y1, c, w=40):
    d.line([x0, y0, x1, y1], fill=c, width=w)
    for x, y in ((x0, y0), (x1, y1)): d.ellipse([x-w/2, y-w/2, x+w/2, y+w/2], fill=c)


def hand(d, x, y, r=20): d.ellipse([x-r, y-r, x+r, y+r], fill=SKIN)


def star(d, cx, cy, r, c):
    pts = []
    for i in range(10):
        a = -math.pi/2+i*math.pi/5; rr = r if i % 2 == 0 else r*0.45
        pts.append((cx+rr*math.cos(a), cy+rr*math.sin(a)))
    d.polygon(pts, fill=c)


def sweater(d, cx, top, sx, inside):
    """스웨터: cx 가운데, top 목선 y, sx 가로 비율(뒤집을 때 0까지 접힘)."""
    w = 96*sx; h = 210
    if w < 3: return
    body, edge = (IN_C, IN_SEAM) if inside else (OUT_C, OUT_D)
    # 소매(짧게, 몸 옆으로 내려옴)
    for s in (-1, 1):
        x0 = cx+s*w; d.rounded_rectangle([min(x0, x0+s*44*sx), top+16, max(x0, x0+s*44*sx), top+150], radius=int(18*max(sx, .3)), fill=body)
    d.rounded_rectangle([cx-w, top, cx+w, top+h], radius=int(40*max(sx, .3)), fill=body)
    if inside:
        # 바깥으로 나온 솔기 선 + 목 앞 라벨
        for s in (-1, 1):
            d.line([cx+s*(w-10), top+30, cx+s*(w-10), top+h-14], fill=edge, width=5)
            d.line([cx+s*w, top+40, cx+s*(w+44*sx), top+40], fill=edge, width=5)
        d.line([cx-w+14, top+h-18, cx+w-14, top+h-18], fill=edge, width=5)
        if sx > 0.5: d.rectangle([cx-16*sx, top-6, cx+16*sx, top+30], fill=(255, 255, 255), outline=(200, 200, 200), width=3)
    else:
        d.rounded_rectangle([cx-w, top+h-26, cx+w, top+h], radius=12, fill=edge)
        star(d, cx, top+92, 40*sx if sx > .2 else 0, STAR)
    d.arc([cx-34*sx, top-20, cx+34*sx, top+26], 0, 180, fill=edge, width=6)


def scene(t):
    tt = min(t, FREEZE)
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    d.rectangle([0, 880, W, H], fill=FLOOR); d.line([0, 880, W, 880], fill=FLOOR_D, width=4)
    d.rounded_rectangle([60, 330, 230, 640], radius=14, fill=(226, 212, 196))   # 옷장 문
    d.ellipse([200, 470, 216, 486], fill=(190, 172, 156))
    d.text((W/2, 64), '아침, 옷 입다가', font=FTI, fill=TXT, anchor='mm')
    sway = 4*math.sin(tt*1.5)

    # 엄마(오른쪽 뒤, 서 있음)
    d.rounded_rectangle([MX-100, 580, MX+100, 900], radius=60, fill=MOM_SHIRT)
    face(d, MX, 524-sway*0.4, 84, 0, 'smile', hair=(110, 84, 74))
    arm(d, MX-92, 640, MX-104, 780, MOM_D, 36); hand(d, MX-104, 790, 18)
    arm(d, MX+92, 640, MX+104, 780, MOM_D, 36); hand(d, MX+104, 790, 18)

    # 아빠(왼쪽, 무릎 꿇고 앉음 → 키를 맞춤)
    d.rounded_rectangle([DX-116, 580, DX+116, 890], radius=66, fill=DAD_SHIRT)
    face(d, DX, 500+sway*0.4, 90, 0, 'smile')

    # 첫째(가운데, 서 있음)
    d.rounded_rectangle([KX-70, 800, KX-10, 960], radius=24, fill=PANTS)
    d.rounded_rectangle([KX+10, 800, KX+70, 960], radius=24, fill=PANTS)
    for s_ in (-1, 1):   # 맨팔(스웨터 벗었을 때 보임): 짧은 속옷 소매 + 팔
        arm(d, KX+s_*104, 640, KX+s_*118, 766, SKIN, 34)
        d.rounded_rectangle([KX+s_*88-(30 if s_ > 0 else -30)*0 - 30, 636, KX+s_*88+30, 690], radius=20, fill=UNDER)
    d.rounded_rectangle([KX-88, 612, KX+88, 822], radius=40, fill=UNDER)
    kid_mood = 'wow' if (T_AGAIN-0.2 < tt < T_AGAIN+1.4) else 'smile'
    face(d, KX, 534, 78, 0, kid_mood)

    # 스웨터 위치: 입고 있음 → 아빠 손으로 → 뒤집기 → 다시 입음
    top0 = 614; hx, hy = 395, 640
    inside = tt < (FLIP0+FLIP1)/2
    if tt < OFF0:
        cx, top, sx = KX, top0, 1
    elif tt < FLIP0:
        q = ease((tt-OFF0)/(FLIP0-OFF0)); cx, top, sx = lerp(KX, hx, q), lerp(top0, hy, q), lerp(1, .8, q)
    elif tt < FLIP1:
        q = (tt-FLIP0)/(FLIP1-FLIP0); cx, top, sx = hx, hy, .8*abs(math.cos(math.pi*q))
    elif tt < ON1:
        q = ease((tt-FLIP1)/(ON1-FLIP1)); cx, top, sx = lerp(hx, KX, q), lerp(hy, top0, q), lerp(.8, 1, q)
    else:
        cx, top, sx = KX, top0, 1
    worn = tt < OFF0 or tt >= ON1
    if worn:
        sweater(d, cx, top, sx, inside)
    # 첫째 손(소매 끝 / 벗었을 땐 몸 옆)
    for s in (-1, 1): hand(d, KX+s*118, 770, 17)
    if not worn:
        sweater(d, cx, top, sx, inside)

    # 아빠 팔: 기본은 몸 앞, 라벨 가리키기, 스웨터 잡기
    rest_l, rest_r = (DX-60, 820), (DX+70, 800)
    if R0 <= tt < OFF0:
        q = ease((tt-R0)/(R1-R0)); rx, ry = lerp(rest_r[0], KX-6, q), lerp(rest_r[1], top0+14, q)
        lx, ly = rest_l
    elif OFF0 <= tt < ON1:
        lx, ly = cx-60*max(sx, .25), top+40; rx, ry = cx+60*max(sx, .25), top+40
    elif tt >= ON1:
        q = ease((tt-ON1)/0.6); lx, ly = lerp(KX-60, rest_l[0], q), lerp(top0+40, rest_l[1], q)
        rx, ry = lerp(KX+60, rest_r[0], q), lerp(top0+40, rest_r[1], q)
    else:
        (lx, ly), (rx, ry) = rest_l, rest_r
    arm(d, DX-100, 650, lerp(DX-100, lx, .55), lerp(650, ly, .55), DAD_D); hand(d, lx, ly)
    arm(d, DX+100, 650, lerp(DX+100, rx, .55), lerp(650, ry, .55), DAD_D); hand(d, rx, ry)

    # 아기 매트(오른쪽 앞 바닥)
    d.rounded_rectangle([640, 900, 1060, 1066], radius=40, fill=MAT, outline=MAT_D, width=6)
    d.rounded_rectangle([780, 940, 980, 1030], radius=44, fill=BLANK)
    face(d, 730, 984, 44, 0, 'wow' if FLIP0 < tt < ON1+0.6 else 'smile', baby=True)
    kick = 7*math.sin(tt*3)
    d.ellipse([970, 950+kick, 1000, 980+kick], fill=BABY); d.ellipse([970, 990-kick, 1000, 1020-kick], fill=BABY)

    for on, dur in ((T_SLOW, 1.9), (T_NORM, 1.4), (T_AGAIN, 1.4)):
        speak_mark(d, DX+120, 440, t, on, on+dur)
    speak_mark(d, MX-112, 470, t, T_MOM, T_MOM+0.9)
    if t >= T_MOM:
        a = min(1, (t-T_MOM)/0.4)
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([700, 374, 1040, 430], radius=30, fill=(255, 255, 255, int(235*a)), outline=MOM_D+(int(255*a),), width=5)
        ld.text((870, 402), 'Much better!', font=FB, fill=TXT+(int(255*a),), anchor='mm')
        im.paste(Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB')); d = ImageDraw.Draw(im)
    card(im, EN, KO, 196, min(1, max(0, (t-T_SLOW+0.4)/0.5)), min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_MOM, tts('Much better!', MOM, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('inside_out', scene, TOTAL, clips, out, preview=pv, preview_times=(1.0, 7.8, 10.4, 15.0))
