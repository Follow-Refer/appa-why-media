"""appa say: "Wipe your mouth."(아침 식탁, 우유 마신 뒤). 한 장면 안에서만:
첫째가 우유를 마시고 컵을 내리면 입가에 하얀 우유 수염. 아빠가 말한다(천천히 한 번, 보통 속도로 한 번).
첫째가 냅킨을 들어 닦기 시작하면 아빠가 한 번 더, 수염이 다 지워지면 엄마가 "All clean!"으로 대답한다.
아이 목소리는 합성하지 않는다. 마지막 3초 이상 멈춤. 팔은 몸 크기에 맞게 짧게.
사용: python3 example_say_wipe_your_mouth_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 238, 246); FLOOR = (228, 216, 200)
WIN = (214, 232, 244); WIN_F = (250, 250, 252); SUNNY = (246, 214, 140)
TABLE = (236, 210, 176); TABLE_D = (214, 186, 150)
DAD_SHIRT = (160, 200, 170); MOM_SHIRT = (232, 190, 200); KID_SHIRT = (246, 214, 140)
PANTS = (150, 170, 210); HAIR = (120, 96, 82)
CUP = (196, 208, 232); MILK = (255, 255, 255); BOWL = (232, 150, 120); NAPKIN = (255, 255, 255)

EN, KO = 'Wipe your mouth.', '입 닦자.'
T_SLOW, T_NORM, T_AGAIN, T_MOM = 2.4, 5.0, 8.0, 11.2
D0, D1 = 0.3, 1.9           # 첫째: 컵 들고 마시고 내리기
P0, W0, W1 = 7.0, 8.0, 10.6  # 냅킨 집기, 닦기 시작, 다 닦음
TOTAL = 15.4
TOP = 800                   # 식탁 윗면


def lerp(a, b, k): return a+(b-a)*k


def room(d):
    d.rectangle([0, 900, W, H], fill=FLOOR)
    # 창문(아침 햇살)
    d.rounded_rectangle([640, 380, 1000, 640], radius=20, fill=WIN_F)
    d.rounded_rectangle([660, 400, 980, 620], radius=14, fill=WIN)
    d.ellipse([890, 420, 950, 480], fill=SUNNY)
    d.line([820, 400, 820, 620], fill=WIN_F, width=12)


def table(d):
    d.rounded_rectangle([60, TOP, 1020, TOP+44], radius=18, fill=TABLE)
    d.rectangle([60, TOP+30, 1020, TOP+44], fill=TABLE_D)
    for x in (110, 970): d.rounded_rectangle([x-16, TOP+40, x+16, 1040], radius=10, fill=TABLE_D)
    # 아빠 앞 그릇
    d.chord([180, TOP-60, 320, TOP+40], 0, 180, fill=BOWL)


def person_upper(d, cx, sh, w, shirt, hr):
    """식탁 뒤에 앉은 사람: 몸통 위쪽만 보임. 머리 중심 반환."""
    d.rounded_rectangle([cx-w, sh, cx+w, TOP+20], radius=int(w*0.6), fill=shirt)
    return sh-hr+10


def dad(d, t):
    cx, sh, hr = 250, 600, 86
    hy = person_upper(d, cx, sh, 92, DAD_SHIRT, hr)
    # 짧은 팔: 식탁 위에 올려 둠
    for sx in (-1, 1):
        d.rounded_rectangle([cx+sx*92-22, sh+30, cx+sx*92+22, TOP-6], radius=22, fill=DAD_SHIRT)
        d.ellipse([cx+sx*92-22, TOP-36, cx+sx*92+22, TOP+4], fill=SKIN)
    face(d, cx, hy, hr, 0, 'smile')
    for on, dur in ((T_SLOW, 1.6), (T_NORM, 1.1), (T_AGAIN, 1.1)):
        speak_mark(d, cx+112, hy-30, t, on, on+dur)


def kid(d, t):
    cx, sh, hr = 560, 650, 66
    hy = person_upper(d, cx, sh, 64, KID_SHIRT, hr)
    drink = ease((t-D0)/0.6)*(1-ease((t-D1+0.6)/0.6))      # 컵 올렸다 내리기
    pick = ease((t-P0)/0.8)                                 # 냅킨 올리기
    mouth = (cx, hy+hr*0.52)
    mood = 'wow' if T_SLOW-0.2 < t < P0 else 'smile'
    face(d, cx, hy, hr, 0, mood)
    # 우유 수염: 다 마신 뒤 생기고, 닦는 동안 옅어짐
    ms = min(1, max(0, (t-D1+0.4)/0.4)) * (1-ease((t-W0)/(W1-W0)))
    if ms > 0.02:
        c = tuple(int(lerp(s, 255, ms)) for s in SKIN)
        d.chord([mouth[0]-hr*0.42, mouth[1]-hr*0.34, mouth[0]+hr*0.42, mouth[1]+hr*0.06], 180, 360, fill=c)
    # 왼팔: 식탁 위
    d.rounded_rectangle([cx-64-20, sh+26, cx-64+20, TOP-6], radius=20, fill=KID_SHIRT)
    d.ellipse([cx-84, TOP-32, cx-44, TOP+4], fill=SKIN)
    # 오른손: 컵 → (내려놓음) → 냅킨
    rest = (cx+96, TOP-24)
    if t < P0:
        hx, hy2 = lerp(rest[0], mouth[0]+46, drink), lerp(rest[1], mouth[1]+10, drink)
    else:
        wig = 0.0
        if W0 < t < W1: wig = 14*math.sin((t-W0)*9)
        hx = lerp(rest[0]-30, mouth[0]+50+wig, pick); hy2 = lerp(rest[1], mouth[1]+16, pick)
        # 다 닦으면 손 내림
        down = ease((t-W1)/0.7)
        hx = lerp(hx, cx+80, down); hy2 = lerp(hy2, TOP-24, down)
    d.line([cx+60, sh+40, hx, hy2+20], fill=KID_SHIRT, width=34)
    # 컵: 마시는 동안 손에, 아니면 식탁 위
    if t < P0:
        cxp, cyp = hx+10, hy2-6
        d.rounded_rectangle([cxp-26, cyp-44, cxp+26, cyp+40], radius=12, fill=CUP)
        if drink < 0.5: d.rectangle([cxp-20, cyp-30, cxp+20, cyp-24], fill=MILK)
    else:
        d.rounded_rectangle([cx+150-26, TOP-84, cx+150+26, TOP], radius=12, fill=CUP)
    if t >= P0:
        d.polygon([(hx-6, hy2-34), (hx+40, hy2-20), (hx+30, hy2+30), (hx-14, hy2+18)], fill=NAPKIN, outline=(220, 220, 230))
    else:
        # 식탁 위 냅킨
        d.polygon([(cx-30, TOP-10), (cx+30, TOP-14), (cx+34, TOP+4), (cx-34, TOP+6)], fill=NAPKIN, outline=(220, 220, 230))
    d.ellipse([hx-20, hy2, hx+20, hy2+40], fill=SKIN)


def mom(d, t):
    cx, gy = 880, 1000
    leg, torso = 160, 210
    hip = gy-leg; sh = hip-torso; hy = sh-80
    d.rounded_rectangle([cx-80, hy-58, cx+80, hy+92], radius=60, fill=HAIR)
    for dx in (-30, 30):
        d.rounded_rectangle([cx+dx-24, hip-10, cx+dx+24, gy], radius=20, fill=PANTS)
    d.rounded_rectangle([cx-76, sh, cx+76, hip+20], radius=50, fill=MOM_SHIRT)
    for sx in (-1, 1):
        d.rounded_rectangle([cx+sx*76-20, sh+20, cx+sx*76+20, sh+160], radius=20, fill=MOM_SHIRT)
        d.ellipse([cx+sx*76-20, sh+142, cx+sx*76+20, sh+182], fill=SKIN)
    face(d, cx, hy, 72, 0, 'smile')
    speak_mark(d, cx-96, hy-24, t, T_MOM, T_MOM+0.9)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    room(d)
    d.text((W/2, 64), '아침 식탁, 우유 마신 뒤', font=FTI, fill=TXT, anchor='mm')
    mom(d, t)
    dad(d, t); kid(d, t)
    table(d)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 190, a, min(1, max(0, (t-3.6)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_MOM, tts('All clean!', MOM, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('wipe_your_mouth', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 3.0, 9.0, 12.5))
