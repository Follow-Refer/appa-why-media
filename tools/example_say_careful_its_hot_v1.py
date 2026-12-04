"""appa say: "Careful, it's hot."(부엌, 에어프라이어 앞). 한 장면 안에서만: 아빠가 에어프라이어에서 군고구마 쟁반을 꺼내고,
첫째 손이 쟁반 쪽으로 다가오다 멈춘다. 아빠가 천천히 → 보통 속도로 말하고, 쟁반을 받침 위에 내려놓을 때(행동이 끝날 때) 한 번 더.
엄마(오른쪽)가 "Let it cool down." 짧게 대답. 아이 목소리는 합성하지 않는다. 마지막 3초 멈춤.
사용: python3 example_say_careful_its_hot_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 236, 232); FLOOR = (214, 204, 190)
TOP = (226, 216, 204); CAB = (236, 228, 218); CAB_L = (222, 212, 200)
FRYER = (250, 250, 252); FRYER_D = (196, 200, 214); TRAY = (204, 206, 216); TRIVET = (200, 170, 140)
POT = (190, 140, 160); POT_IN = (246, 214, 140); MITT = (232, 150, 120); STEAM = (255, 255, 255)
DAD_SHIRT = (160, 190, 170); PANTS = (150, 170, 210); KID_SHIRT = (214, 232, 244); KID_PANTS = (196, 208, 232)
MOM_SHIRT = (240, 196, 200); HAIR = (120, 96, 82)
FSM = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 40, index=1)

EN, KO = "Careful, it's hot.", '조심해, 뜨거워.'
REPLY = 'Let it cool down.'
T_SLOW, T_NORM, T_AGAIN, T_MOM = 2.3, 4.9, 9.4, 11.3
P0, P1 = 0.3, 1.8              # 쟁반을 에어프라이어에서 꺼냄
R0, R1, R2 = 1.2, 2.2, 3.8     # 첫째 손이 다가왔다(R1) → 멈췄다 → 거둠(R2~)
M0, M1 = 5.6, 9.2              # 쟁반을 받침으로 옮김
TOTAL = 15.6
CT = 720                       # 조리대 윗면
DX, KX, MX = 380, 730, 935
TW = 140                       # 쟁반 너비


def tray_x(t):
    a = ease((t-P0)/(P1-P0)); x = 560+(505-560)*a          # 꺼내기
    b = ease((t-M0)/(M1-M0)); return x+(250-x)*b          # 받침으로


def counter(d):
    d.rectangle([30, CT, 640, 1010], fill=CAB)
    for x0 in (50, 250, 450):
        d.rounded_rectangle([x0, CT+40, x0+170, 990], radius=10, outline=CAB_L, width=4)
        d.rounded_rectangle([x0+70, CT+60, x0+100, CT+70], radius=4, fill=CAB_L)
    d.rectangle([20, CT-14, 650, CT+16], fill=TOP)


def fryer(d):
    d.rounded_rectangle([470, CT-190, 640, CT-14], radius=26, fill=FRYER, outline=FRYER_D, width=4)
    d.rounded_rectangle([500, CT-170, 610, CT-130], radius=10, fill=FRYER_D)     # 손잡이 창
    d.rectangle([480, CT-60, 630, CT-14], fill=(232, 234, 240))                 # 서랍 자리


def tray(d, t):
    cx = tray_x(t); y = CT-30
    if cx < 330:                                                               # 받침
        pass
    d.rounded_rectangle([250-TW/2-10, CT-22, 250+TW/2+10, CT-14], radius=4, fill=TRIVET)
    d.rounded_rectangle([cx-TW/2, y-10, cx+TW/2, y+10], radius=8, fill=TRAY)
    for k, dx in enumerate((-40, 0, 40)):
        d.ellipse([cx+dx-28, y-40, cx+dx+28, y-8], fill=POT)
    # 김(천천히 흔들리며 위로)
    for j, dx in enumerate((-36, 4, 42)):
        pts = []
        for i in range(7):
            yy = y-52-i*9
            xx = cx+dx+10*math.sin(t*2.2+i*0.55+j)
            pts.append((xx, yy))
        d.line(pts, fill=STEAM, width=7, joint='curve')
    return cx


def dad(d, t, cx_tray):
    cx = DX
    # 두 팔(짧게) 끝에 주황 오븐 장갑, 쟁반 양 끝을 잡음
    for sx, hx in ((cx-70, cx_tray-TW/2-6), (cx+70, cx_tray+TW/2+6)):
        d.line([sx, 616, hx, CT-36], fill=DAD_SHIRT, width=36)
        d.rounded_rectangle([hx-20, CT-58, hx+20, CT-18], radius=16, fill=MITT)
    speak = ((T_SLOW, 1.8), (T_NORM, 1.3), (T_AGAIN, 1.3))
    for on, dur in speak:
        if on <= t <= on+dur:
            for j in range(3):
                r = 18+j*16+6*math.sin((t-on)*8-j)
                d.arc([cx+108-r, 492-r, cx+108+r, 492+r], -40, 40, fill=(232, 150, 120), width=6)


def kid(d, t):
    cx = KX
    for dx in (-24, 24):
        d.rounded_rectangle([cx+dx-20, 900, cx+dx+20, 1010], radius=18, fill=KID_PANTS)
        d.ellipse([cx+dx-24, 998, cx+dx+24, 1024], fill=SKIN)
    d.rounded_rectangle([cx-66, 770, cx+66, 920], radius=42, fill=KID_SHIRT)
    # 오른팔(몸 옆)
    d.rounded_rectangle([cx+52, 780, cx+88, 860], radius=18, fill=KID_SHIRT)
    d.ellipse([cx+53, 850, cx+87, 884], fill=SKIN)
    # 왼팔: 쟁반 쪽으로 살짝 뻗었다가 거둠(짧게, 닿지 않음)
    r = ease((t-R0)/(R1-R0))*(1-ease((t-R2)/1.0))
    sx, sy = cx-58, 796
    hx, hy = sx-50*r, sy+60*(1-r)-80*r
    d.line([sx, sy, hx, hy], fill=KID_SHIRT, width=36)
    d.ellipse([hx-17, hy-16, hx+17, hy+18], fill=SKIN)
    mood = 'wow' if R0 < t < R2+0.6 else 'smile'
    face(d, cx, 710, 66, 0, mood=mood)


def mom(d, t):
    cx = MX
    d.rounded_rectangle([cx-84, 470, cx+84, 630], radius=40, fill=HAIR)
    for dx in (-28, 28):
        d.rounded_rectangle([cx+dx-22, 820, cx+dx+22, 1010], radius=20, fill=PANTS)
        d.ellipse([cx+dx-28, 996, cx+dx+28, 1028], fill=SKIN)
    d.rounded_rectangle([cx-80, 610, cx+80, 840], radius=54, fill=MOM_SHIRT)
    for dx in (-1, 1):
        x0 = cx+dx*80
        d.rounded_rectangle([x0-18, 630, x0+18, 750], radius=18, fill=MOM_SHIRT)
        d.ellipse([x0-17, 738, x0+17, 772], fill=SKIN)
    face(d, cx, 525, 76, 0, mood='smile')
    if T_MOM <= t <= T_MOM+1.2:
        for j in range(3):
            r = 18+j*16+6*math.sin((t-T_MOM)*8-j)
            d.arc([cx-96-r, 512-r, cx-96+r, 512+r], 140, 220, fill=(232, 150, 120), width=6)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    d.rectangle([0, 1000, W, H], fill=FLOOR)
    d.rectangle([20, 420, 650, 432], fill=CAB_L)                               # 벽 선반
    for x0, c in ((60, (214, 232, 244)), (130, (246, 214, 140)), (560, (160, 200, 170))):
        d.rounded_rectangle([x0, 372, x0+46, 420], radius=10, fill=c)
    mom(d, t)
    cxt = tray_x(t)
    d.rounded_rectangle([DX-96, 580, DX+96, 800], radius=60, fill=DAD_SHIRT)
    face(d, DX, 500, 84, 0, mood='smile')
    counter(d); fryer(d); kid(d, t); tray(d, t); dad(d, t, cxt)
    d.text((W/2, 70), '부엌, 에어프라이어 앞', font=FTI, fill=TXT, anchor='mm')
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 190, a, min(1, max(0, (t-3.6)/0.6)))
    if t >= T_MOM:
        b = min(1, (t-T_MOM)/0.4)
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        w = dl.textlength(REPLY, font=FSM); cx = min(MX-20, W-w/2-50)
        dl.rounded_rectangle([cx-w/2-30, 384, cx+w/2+30, 438], radius=28, fill=(255, 255, 255, int(230*b)), outline=(240, 196, 200, int(255*b)), width=4)
        dl.text((cx, 411), REPLY, font=FSM, fill=TXT+(int(255*b),), anchor='mm')
        im.paste(Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB'))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)), (T_MOM, tts(REPLY, MOM, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('careful_its_hot', scene, TOTAL, clips, out, preview=pv, preview_times=(1.9, 4.5, 9.4, None))
