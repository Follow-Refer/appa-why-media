"""appa say: "Look, it's snowing!"(아침, 거실 창가). 한 장면 안에서만: 커튼이 열리면 창밖에 눈이 내린다.
아빠가 둘째를 안고 천천히 → 보통 속도로 말하고, 창밖 지붕·나무·바닥이 하얗게 덮이면(행동이 끝날 때) 한 번 더.
엄마(오른쪽)가 "So pretty." 짧게 대답. 첫째는 창 앞에서 구경. 아이 목소리는 합성하지 않는다. 마지막 3초 멈춤.
사용: python3 example_say_its_snowing_v1.py out.mp4 [preview.png]"""
import sys, math, random
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 236, 232); FLOOR = (214, 204, 190)
SKY = (206, 212, 226); FAR = (184, 196, 214); ROOF = (200, 160, 150); TRUNK = (170, 140, 120); TREE = (160, 200, 170)
GROUND = (170, 196, 170); SNOW = (255, 255, 255); FRAME = (250, 248, 252); CURT = (246, 214, 140); CURT_D = (232, 196, 120)
DAD_SHIRT = (160, 190, 170); PANTS = (150, 170, 210); KID_SHIRT = (214, 232, 244); KID_PANTS = (196, 208, 232)
MOM_SHIRT = (240, 196, 200); ONESIE = (255, 250, 240); HAIR = (120, 96, 82)
FSM = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 40, index=1)

EN, KO = "Look, it's snowing!", '봐, 눈 온다!'
REPLY = 'So pretty.'
T_SLOW, T_NORM, T_AGAIN, T_MOM = 2.3, 4.9, 9.4, 11.2
C0, C1 = 0.4, 2.0             # 커튼 열림
S0, S1 = 5.6, 9.2             # 창밖이 하얗게 덮임
TOTAL = 15.5
WX0, WX1, WY0, WY1 = 330, 750, 400, 760   # 창
DX, KX, MX = 175, 540, 905

random.seed(4)
FLAKES = [(random.uniform(WX0, WX1), random.uniform(0, 1), random.uniform(5, 10), random.uniform(0.07, 0.12), random.uniform(0, 6.28)) for _ in range(60)]


def window(d, t):
    k = ease((t-S0)/(S1-S0))
    d.rectangle([WX0, WY0, WX1, WY1], fill=SKY)
    d.rectangle([WX0, 560, WX1, 640], fill=FAR)                           # 먼 아파트 줄
    for x in range(WX0+20, WX1, 90): d.rectangle([x, 545, x+60, 640], fill=FAR)
    gy = 690
    d.rectangle([WX0, gy, WX1, WY1], fill=GROUND)
    if k > 0: d.rectangle([WX0, gy-int(6*k), WX1, WY1], fill=tuple(int(g+(255-g)*k) for g in GROUND))
    # 작은 집 지붕
    d.rectangle([420, 620, 540, gy], fill=(236, 226, 214)); d.polygon([(400, 625), (480, 570), (560, 625)], fill=ROOF)
    if k > 0: d.polygon([(400, 625), (480, 570), (560, 625), (560, 625-14*k), (480, 570-14*k), (400, 625-14*k)], fill=SNOW)
    # 나무
    d.rectangle([640, 630, 656, gy], fill=TRUNK); d.ellipse([600, 560, 696, 650], fill=TREE)
    if k > 0: d.chord([600, 560-6*k, 696, 640], 180, 360, fill=tuple(int(c+(255-c)*k) for c in TREE))
    # 눈송이
    if t > C0:
        for x, ph, r, sp, w in FLAKES:
            y = WY0+((ph+t*sp) % 1)*(WY1-WY0)
            xx = x+10*math.sin(t*1.2+w)
            if WX0+r < xx < WX1-r: d.ellipse([xx-r, y-r, xx+r, y+r], fill=SNOW)
    # 창틀
    d.rectangle([WX0, WY0, WX1, WY1], outline=FRAME, width=18)
    d.line([(WX0+WX1)/2, WY0, (WX0+WX1)/2, WY1], fill=FRAME, width=12)
    d.rectangle([WX0-24, WY1, WX1+24, WY1+22], fill=FRAME)                # 창턱
    # 커튼(양옆으로 열림)
    o = ease((t-C0)/(C1-C0)); half = (WX1-WX0)/2+30
    lw = half*(1-o)+40*o
    d.rectangle([WX0-30, WY0-12, WX0-30+lw, WY1+10], fill=CURT)
    d.rectangle([WX1+30-lw, WY0-12, WX1+30, WY1+10], fill=CURT)
    for x0 in (WX0-30, WX1+30-lw):
        for j in range(1, int(lw//40)+1): d.line([x0+j*40, WY0-12, x0+j*40, WY1+10], fill=CURT_D, width=3)
    d.rectangle([WX0-50, WY0-24, WX1+50, WY0-12], fill=(200, 190, 180))   # 커튼봉


def speak(d, x, y, t, spans, left=True):
    for on, dur in spans:
        if on <= t <= on+dur:
            for j in range(3):
                r = 18+j*16+6*math.sin((t-on)*8-j)
                a0, a1 = (140, 220) if left else (-40, 40)
                d.arc([x-r, y-r, x+r, y+r], a0, a1, fill=(232, 150, 120), width=6)


def dad(d, t):
    cx = DX
    for dx in (-34, 34):
        d.rounded_rectangle([cx+dx-26, 820, cx+dx+26, 1010], radius=22, fill=PANTS)
        d.ellipse([cx+dx-32, 996, cx+dx+32, 1030], fill=SKIN)
    d.rounded_rectangle([cx-96, 580, cx+96, 840], radius=60, fill=DAD_SHIRT)
    face(d, cx, 500, 84, 0, mood='smile')
    speak(d, cx+108, 492, t, ((T_SLOW, 1.7), (T_NORM, 1.2), (T_AGAIN, 1.2)), left=False)


def baby(d, t):
    cx, cy = DX+18, 700                                                  # 아빠 가슴 앞에 안긴 둘째
    d.rounded_rectangle([cx-56, cy-6, cx+56, cy+112], radius=40, fill=ONESIE, outline=(226, 220, 210), width=3)
    look = 'wow' if t > S0 else 'smile'
    face(d, cx, cy-30, 44, 0, mood=look, baby=True)
    # 아빠 두 팔(짧게, 둘째를 감싸 안음)
    d.line([DX-84, 610, cx-40, cy+90], fill=DAD_SHIRT, width=40)
    d.ellipse([cx-62, cy+70, cx-18, cy+110], fill=SKIN)
    d.line([DX+84, 610, cx+46, cy+60], fill=DAD_SHIRT, width=40)
    d.ellipse([cx+26, cy+40, cx+70, cy+80], fill=SKIN)


def kid(d, t):
    cx = KX
    for dx in (-24, 24):
        d.rounded_rectangle([cx+dx-20, 900, cx+dx+20, 1010], radius=18, fill=KID_PANTS)
        d.ellipse([cx+dx-24, 998, cx+dx+24, 1024], fill=SKIN)
    d.rounded_rectangle([cx-66, 770, cx+66, 920], radius=42, fill=KID_SHIRT)
    for dx in (-1, 1):                                                   # 짧은 팔, 창턱에 손
        x0 = cx+dx*70
        d.rounded_rectangle([x0-18, 780, x0+18, 860], radius=18, fill=KID_SHIRT)
        d.ellipse([x0-17, 850, x0+17, 882], fill=SKIN)
    face(d, cx, 710, 66, 0, mood='wow' if t > C1 else 'smile')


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
    speak(d, cx-96, 512, t, ((T_MOM, 0.9),), left=True)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    d.rectangle([0, 960, W, H], fill=FLOOR)
    window(d, t)
    kid(d, t); dad(d, t); baby(d, t); mom(d, t)
    d.text((W/2, 70), '아침, 거실 창가', font=FTI, fill=TXT, anchor='mm')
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
    build('its_snowing', scene, TOTAL, clips, out, preview=pv, preview_times=(1.0, 4.0, 9.8, None))
