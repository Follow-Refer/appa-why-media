"""appa say: "Push the button."(아파트 엘리베이터 앞, 나가는 길). 한 장면 안에서만: 아빠가 첫째에게 버튼을 맡기며 말하고,
첫째가 아래 화살표 버튼을 누르면 불이 들어오고 '딩' 소리. 둘째를 안은 엄마가 "Going down!" 하고, 엘리베이터 문이 열린다.
소리: 아빠 목소리로 천천히 → 보통 속도 → (버튼을 누를 때) 한 번 더, 엄마 대답 한 줄. 아이 목소리는 합성하지 않는다. 마지막 3초 멈춤.
사용: python3 example_say_push_the_button_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (238, 232, 242); FLOOR = (226, 218, 210); FLOOR_L = (214, 206, 198)
DOOR = (206, 210, 228); DOOR_D = (180, 186, 210); FRAME = (190, 194, 214); INSIDE = (246, 238, 222)
PANEL = (222, 224, 236); BTN = (250, 250, 252); LIT = (246, 214, 140); ARROW = (150, 146, 168)
DAD_SHIRT = (160, 200, 170); KID_SHIRT = (246, 214, 140); MOM_SHIRT = (240, 196, 200)
PANTS = (150, 170, 210); HAIR = (120, 96, 82); BLANKET = (214, 232, 244)

EN, KO = 'Push the button.', '버튼 눌러'
T_SLOW, T_NORM, T_AGAIN = 2.2, 4.8, 7.6
R0, R1 = 7.4, 8.3            # 첫째 손이 버튼으로 가는 시간
T_PRESS = 8.4
T_MOM = 9.6
O0, O1 = 11.2, 12.8          # 문 열림
TOTAL = 16.0
MX, DX, KX = 120, 320, 885
GY = 1000
DL, DR, DT, DB = 450, 720, 330, 900   # 엘리베이터 문
BX, BUP, BDN = 790, 655, 715          # 버튼 x, 위·아래 버튼 y


def backdrop(d, t):
    d.rectangle([0, 0, W, 880], fill=WALL)
    d.rectangle([0, 880, W, H], fill=FLOOR)
    for x in range(-40, W, 160):
        d.line([x, 880, x-60, H], fill=FLOOR_L, width=4)
    d.rounded_rectangle([DL-26, DT-26, DR+26, DB+6], radius=14, fill=FRAME)
    d.rectangle([DL, DT, DR, DB], fill=INSIDE)
    d.rounded_rectangle([DL+60, DT+60, DR-60, DT+90], radius=10, fill=(236, 226, 206))  # 안쪽 손잡이
    o = ease((t-O0)/(O1-O0)); half = (DR-DL)/2; gap = (half-12)*o
    d.rectangle([DL, DT, DL+half-gap, DB], fill=DOOR)
    d.rectangle([DL+half+gap, DT, DR, DB], fill=DOOR)
    d.line([DL+half-gap, DT, DL+half-gap, DB], fill=DOOR_D, width=5)
    d.line([DL+half+gap, DT, DL+half+gap, DB], fill=DOOR_D, width=5)
    # 버튼 판
    d.rounded_rectangle([BX-42, BUP-50, BX+42, BDN+50], radius=16, fill=PANEL, outline=FRAME, width=4)
    lit = t >= T_PRESS
    for y, up in ((BUP, True), (BDN, False)):
        on = lit and not up
        d.ellipse([BX-28, y-28, BX+28, y+28], fill=LIT if on else BTN, outline=FRAME, width=3)
        if up: d.polygon([(BX, y-13), (BX-13, y+10), (BX+13, y+10)], fill=ARROW)
        else: d.polygon([(BX, y+13), (BX-13, y-10), (BX+13, y-10)], fill=(200, 150, 90) if on else ARROW)
    if lit and t < T_PRESS+1.2:                     # 눌렀을 때 작은 반짝임
        b = 1-(t-T_PRESS)/1.2
        for a in range(0, 360, 60):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            d.line([BX+ca*40, BDN+sa*40, BX+ca*(40+14*b+4), BDN+sa*(40+14*b+4)], fill=(246, 190, 120), width=5)


def arm(d, sx, sy, hx, hy, col, w=40, hr=22):
    d.line([sx, sy, hx, hy], fill=col, width=w)
    d.ellipse([sx-w/2, sy-w/2, sx+w/2, sy+w/2], fill=col)
    d.ellipse([hx-hr, hy-hr, hx+hr, hy+hr], fill=SKIN)


def waves(d, x, y, t, spans, side):
    a0, a1 = (140, 220) if side == 'L' else (-40, 40)
    for on, dur in spans:
        if on <= t <= on+dur:
            for j in range(3):
                r = 18+j*16+6*math.sin((t-on)*8-j)
                d.arc([x-r, y-r, x+r, y+r], a0, a1, fill=(232, 150, 120), width=6)


def dad(d, t):
    cx = DX
    for dx in (-36, 36):
        d.rounded_rectangle([cx+dx-28, 740, cx+dx+28, GY], radius=26, fill=PANTS)
        d.ellipse([cx+dx-32, GY-20, cx+dx+32, GY+12], fill=SKIN)
    d.rounded_rectangle([cx-100, 500, cx+100, 760], radius=70, fill=DAD_SHIRT)
    arm(d, cx-90, 530, cx-118, 700, DAD_SHIRT)
    k = ease((t-T_SLOW)/0.8)                        # 오른손: 버튼 쪽으로 손바닥 살짝
    arm(d, cx+90, 530, cx+120+30*k, 700-20*k, DAD_SHIRT)
    face(d, cx, 410, 96, 0, mood='smile')
    waves(d, cx+126, 410, t, ((T_SLOW, 1.6), (T_NORM, 1.1), (T_AGAIN, 1.1)), 'R')


def kid(d, t):
    cx = KX; s = 0.95; hip = GY-130*s; sh = hip-170*s
    for dx in (-28, 28):
        d.rounded_rectangle([cx+dx-21, hip-10, cx+dx+21, GY], radius=19, fill=PANTS)
        d.ellipse([cx+dx-27, GY-18, cx+dx+27, GY+8], fill=SKIN)
    d.rounded_rectangle([cx-68, sh, cx+68, hip+17], radius=44, fill=KID_SHIRT)
    arm(d, cx+68, sh+26, cx+80, sh+136, KID_SHIRT, 36, 20)
    p = ease((t-R0)/(R1-R0))
    if t > T_PRESS+1.0: p = 1-ease((t-T_PRESS-1.0)/0.7)   # 누르고 나면 손 내림
    rest = (cx-80, sh+136); tgt = (BX+30, BDN)
    hx = rest[0]+(tgt[0]-rest[0])*p; hy = rest[1]+(tgt[1]-rest[1])*p
    arm(d, cx-62, sh+26, hx, hy, KID_SHIRT, 36, 20)
    face(d, cx, sh-58, 74, 0, mood='wow' if T_PRESS <= t < T_PRESS+1.5 else 'smile')


def mom(d, t):
    cx = MX
    d.rounded_rectangle([cx-80, 470, cx+80, 620], radius=40, fill=HAIR)
    for dx in (-26, 26):
        d.rounded_rectangle([cx+dx-21, 780, cx+dx+21, GY], radius=19, fill=PANTS)
        d.ellipse([cx+dx-27, GY-18, cx+dx+27, GY+10], fill=SKIN)
    d.rounded_rectangle([cx-76, 600, cx+76, 810], radius=52, fill=MOM_SHIRT)
    face(d, cx, 520, 74, 0, mood='smile')
    # 품에 안은 둘째: 담요 + 얼굴, 엄마 팔이 담요를 감싼다
    d.rounded_rectangle([cx-56, 640, cx+86, 730], radius=44, fill=BLANKET)
    face(d, cx+50, 668, 34, 0, mood='smile', baby=True)
    d.line([cx-62, 640, cx+20, 735], fill=MOM_SHIRT, width=30)
    d.ellipse([cx+8, 720, cx+38, 750], fill=SKIN)
    waves(d, cx+90, 520, t, ((T_MOM, 1.0),), 'R')


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    backdrop(d, t)
    d.text((W/2, 56), '엘리베이터 앞, 나가는 길', font=FTI, fill=TXT, anchor='mm')
    mom(d, t); dad(d, t); kid(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 200, a, min(1, max(0, (t-3.4)/0.6)))
    return im


def ding():
    n = int(0.9*SR); x = np.arange(n)/SR; y = np.zeros(n, dtype=np.float32)
    for f0, st in ((1318.5, 0.0), (1046.5, 0.28)):
        m = x >= st; tt = x[m]-st
        y[m] += (0.18*np.sin(2*np.pi*f0*tt)*np.exp(-tt*5)*np.minimum(1, tt/0.01)).astype(np.float32)
    return y


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_PRESS+0.05, ding()), (T_MOM, tts('Going down!', MOM, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('push_the_button', scene, TOTAL, clips, out, preview=pv, preview_times=(1.0, 5.5, 8.6, 15.0))
