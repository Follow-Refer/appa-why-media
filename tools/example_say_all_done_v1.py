"""appa say: "All done?"(아침 식탁). 한 장면 안에서만: 첫째가 숟가락으로 마지막 한 입을 먹고 숟가락을 내려놓으면,
왼쪽에 선 아빠가 묻고, 첫째가 고개를 끄덕인 뒤 빈 그릇을 아빠 쪽으로 밀어 준다. 오른쪽 바운서에 둘째.
소리: 아빠 목소리로 천천히 → 보통 속도 → (그릇을 다 밀면) 한 번 더. 아이 목소리는 합성하지 않는다. 마지막 3초 멈춤.
사용: python3 example_say_all_done_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 234, 244); FLOOR = (232, 222, 210); TRIM = (214, 204, 222)
DAD_SHIRT = (160, 200, 170); KID_SHIRT = (246, 214, 140); PANTS = (150, 170, 210)
TABLE = (226, 200, 170); TABLE_D = (204, 176, 146); CHAIR = (200, 186, 216)
BOWL = (214, 232, 244); BOWL_D = (170, 196, 222); SPOON = (176, 184, 204)
BOUNCER = (214, 196, 232); BOUNCER_D = (190, 170, 214); BLANKET = (250, 236, 206)
EGG_W = (255, 255, 255); EGG_Y = (246, 214, 140); PLATE = (250, 250, 252)

EN, KO = 'All done?', '다 먹었어?'
EAT1 = 1.6                     # 마지막 한 입 후 숟가락 내려놓기 끝
T_SLOW, T_NORM, T_AGAIN = 2.2, 5.0, 10.2
NOD0, NOD1 = 7.0, 8.0          # 고개 끄덕
P0, P1 = 8.2, 9.8              # 그릇 밀기
TOTAL = 14.6
DX = 175                       # 아빠
KX = 660                       # 첫째(의자에 앉음)
TOP = 760                      # 식탁 윗면
BXR = 940                      # 바운서
GY = 1000


def backdrop(d):
    d.rectangle([0, 0, W, 880], fill=WALL)
    d.rectangle([0, 860, W, 880], fill=TRIM)
    d.rectangle([0, 880, W, H], fill=FLOOR)
    d.rounded_rectangle([420, 360, 640, 520], radius=18, fill=(222, 236, 246), outline=TRIM, width=8)   # 창문(아침 햇살)
    d.line([530, 360, 530, 520], fill=TRIM, width=6)
    d.ellipse([440, 380, 490, 430], fill=(246, 226, 170))


def table(d):
    d.rounded_rectangle([300, TOP, 840, TOP+34], radius=14, fill=TABLE)
    for x in (330, 790):
        d.rounded_rectangle([x, TOP+30, x+24, GY], radius=8, fill=TABLE_D)
    # 아빠 앞 접시(계란 프라이)
    d.ellipse([318, TOP-18, 430, TOP+8], fill=PLATE, outline=TRIM, width=3)
    d.ellipse([344, TOP-16, 404, TOP+2], fill=EGG_W); d.ellipse([363, TOP-14, 385, TOP-2], fill=EGG_Y)


def bowl_x(t):
    return 610-100*ease((t-P0)/(P1-P0))


def bowl(d, t):
    bx = bowl_x(t)
    d.chord([bx-62, TOP-70, bx+62, TOP+4], 0, 180, fill=BOWL, outline=BOWL_D, width=4)
    d.ellipse([bx-62, TOP-44, bx+62, TOP-26], fill=(236, 244, 250), outline=BOWL_D, width=4)   # 빈 그릇 안쪽
    return bx


def arm(d, sx, sy, hx, hy, col, w=36):
    d.line([sx, sy, hx, hy], fill=col, width=w)
    d.ellipse([sx-w/2, sy-w/2, sx+w/2, sy+w/2], fill=col)
    d.ellipse([hx-21, hy-20, hx+21, hy+20], fill=SKIN)


def dad(d, t):
    cx = DX
    for dx in (-36, 36):
        d.rounded_rectangle([cx+dx-28, 740, cx+dx+28, GY], radius=26, fill=PANTS)
        d.ellipse([cx+dx-32, GY-20, cx+dx+32, GY+12], fill=SKIN)
    d.rounded_rectangle([cx-100, 500, cx+100, 760], radius=70, fill=DAD_SHIRT)
    arm(d, cx-90, 530, cx-118, 700, DAD_SHIRT, 40)
    arm(d, cx+90, 530, cx+118, 700, DAD_SHIRT, 40)                       # 팔은 몸 옆에 짧게
    face(d, cx, 410, 96, 0, mood='smile')
    for on, dur in ((T_SLOW, 1.4), (T_NORM, 1.0), (T_AGAIN, 1.0)):
        speak_mark(d, cx+126, 410, t, on, on+dur)


def kid(d, t, bx, body=False):
    cx = KX
    nod = 14*math.sin((t-NOD0)/(NOD1-NOD0)*2*math.pi) if NOD0 < t < NOD1 else 0
    nod = abs(nod)
    if body:
        d.rounded_rectangle([KX-48, 640, KX+92, 990], radius=24, fill=CHAIR)            # 의자 등받이(아이 뒤)
        d.rounded_rectangle([cx-66, 610, cx+66, TOP+20], radius=44, fill=KID_SHIRT)    # 앉은 몸(식탁 위로 보임)
        look = 'wow' if T_SLOW-0.1 < t < 4.0 else 'smile'
        face(d, cx, 538+nod, 74, 0, mood=look)
        return
    # 오른손: 숟가락. 0~EAT1 입 쪽에서 그릇 옆으로 내려놓기
    e = ease(t/EAT1)
    hx = cx-40-60*e; hy = 600+(TOP-24-600)*e
    arm(d, cx+40, 640, hx, hy, KID_SHIRT)
    d.line([hx-6, hy-4, hx-58, hy-30+26*e], fill=SPOON, width=9)
    d.ellipse([hx-74, hy-42+26*e, hx-48, hy-22+26*e], fill=SPOON)
    # 왼손: 밀 때 그릇 오른쪽 가장자리에
    if t >= P0-0.4:
        arm(d, cx-50, 650, bx+70, TOP-26, KID_SHIRT)


def bouncer(d):
    cx = BXR
    d.ellipse([cx-120, 960, cx+120, 992], fill=BOUNCER_D)
    d.line([cx-90, 976, cx-56, 920], fill=BOUNCER_D, width=12); d.line([cx+90, 976, cx+56, 920], fill=BOUNCER_D, width=12)
    d.rounded_rectangle([cx-112, 850, cx+112, 940], radius=45, fill=BOUNCER)
    d.rounded_rectangle([cx-50, 872, cx+96, 928], radius=28, fill=BLANKET)
    face(d, cx-74, 872, 38, 0, mood='smile', baby=True)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    backdrop(d)
    d.text((W/2, 70), '아침 식탁, 마지막 한 입', font=FTI, fill=TXT, anchor='mm')
    kid(d, t, 0, body=True); table(d); bx = bowl(d, t); kid(d, t, bx); dad(d, t); bouncer(d)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 200, a, min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('all_done', scene, TOTAL, clips, out, preview=pv, preview_times=(0.8, 4.5, 9.0, 13.8))
