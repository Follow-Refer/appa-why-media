"""appa say: "Bless you!"(저녁 거실, 블록 놀이). 한 장면 안에서만: 거실 매트에 아빠와 첫째가 앉아 블록을 쌓는다.
첫째가 팔꿈치에 대고 "엣취!" → 아빠가 천천히 → 보통 속도로 "Bless you!". 한 번 더 엣취 하면 아빠가 또 "Bless you!",
옆에 선 엄마가 휴지 상자를 들고 "Here's a tissue.". 아이 목소리는 합성하지 않는다. 마지막 3초 이상 멈춤.
사용: python3 example_say_bless_you_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (236, 232, 244); FLOOR = (220, 208, 192); MAT = (214, 232, 244); MAT_D = (196, 216, 234)
DAD_SHIRT = (160, 200, 170); PANTS = (150, 170, 210); KID_SHIRT = (246, 214, 140); KID_D = (232, 196, 122)
MOM_SHIRT = (240, 196, 200); HAIR = (120, 96, 82); WIN = (196, 208, 232); LAMP = (246, 214, 140)
BLOCKS = ((236, 170, 150), (160, 200, 170), (140, 160, 210), (246, 214, 140))
FSM = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 40, index=1)
FSN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 46, index=1)

EN, KO = 'Bless you!', '재채기했을 때 해 주는 말'
REPLY = "Here's a tissue."
SNEEZES = (1.0, 7.6)
T_SLOW, T_NORM, T_AGAIN, T_MOM = 2.2, 4.8, 8.7, 11.0
TOTAL = 16.0
DX, KX, MX = 250, 560, 870


def room(d):
    d.rectangle([0, 0, W, 900], fill=WALL)
    d.rounded_rectangle([690, 330, 900, 470], radius=16, fill=WIN)            # 저녁 창
    d.line([795, 330, 795, 470], fill=WALL, width=8)
    d.ellipse([735, 350, 765, 380], fill=(252, 238, 190))                      # 창밖 달
    d.rectangle([0, 900, W, H], fill=FLOOR)
    d.rounded_rectangle([90, 830, 760, 1000], radius=40, fill=MAT, outline=MAT_D, width=5)


def sitter(d, cx, top, s, shirt, head_r, mood, arms=True):
    """바닥에 앉은 사람(앞에서 봄): 무릎은 옆으로, 팔은 짧게."""
    base = top+250*s
    d.rounded_rectangle([cx-120*s, base-40*s, cx+120*s, base+30*s], radius=int(34*s), fill=PANTS)   # 접은 다리
    for dx in (-1, 1): d.ellipse([cx+dx*110*s-26*s, base-6*s, cx+dx*110*s+26*s, base+28*s], fill=SKIN)
    d.rounded_rectangle([cx-80*s, top, cx+80*s, base], radius=int(54*s), fill=shirt)
    if arms:
        for dx in (-1, 1):
            x0 = cx+dx*78*s
            d.rounded_rectangle([x0-20*s, top+20*s, x0+20*s, top+150*s], radius=int(20*s), fill=shirt)
            d.ellipse([x0-19*s, top+136*s, x0+19*s, top+174*s], fill=SKIN)
    face(d, cx, top-head_r+10*s, head_r, 0, mood)


def sneeze_k(t):
    for s0 in SNEEZES:
        if s0-0.5 <= t <= s0+1.1: return s0
    return None


def kid(d, t):
    s0 = sneeze_k(t)
    top = 650
    # 블록 탑(아이 앞, 매트 위)
    n = 4 if t < SNEEZES[0] else 4
    for i in range(n):
        x = KX-150+(i % 2)*6; y = 925-i*46
        d.rounded_rectangle([x-36, y-22, x+36, y+22], radius=8, fill=BLOCKS[i])
    base = top+250*0.9
    d.rounded_rectangle([KX-108, base-36, KX+108, base+27], radius=30, fill=PANTS)
    for dx in (-1, 1): d.ellipse([KX+dx*99-23, base-5, KX+dx*99+23, base+25], fill=SKIN)
    d.rounded_rectangle([KX-72, top, KX+72, base], radius=48, fill=KID_SHIRT)
    # 왼팔(화면 왼쪽): 몸 옆으로 짧게, 블록 쪽 손
    d.rounded_rectangle([KX-88, top+18, KX-52, top+130], radius=18, fill=KID_SHIRT)
    d.ellipse([KX-89, top+118, KX-53, top+152], fill=SKIN)
    hy = top-66+10                                     # 얼굴 중심
    # 오른팔: 재채기할 때 팔꿈치를 입 앞으로
    if s0 is not None:
        k = ease((t-(s0-0.5))/0.4) if t < s0 else (1 if t < s0+0.7 else 1-ease((t-s0-0.7)/0.4))
    else:
        k = 0
    face(d, KX, hy, 66, 0.3 if (s0 is not None and s0-0.15 <= t <= s0+0.45) else 0,
         'wow' if (s0 is not None and t > s0+0.45) else 'smile')
    sx, sy = KX+62, top+28
    ex = sx+4*(1-k)+(-34)*k; ey = top+120*(1-k)+(hy+36-top)*k        # 팔꿈치
    wx = ex+0*(1-k)+60*k; wy = ey+30*(1-k)-58*k                       # 손목
    d.line([sx, sy, ex, ey], fill=KID_D, width=38); d.line([ex, ey, wx, wy], fill=KID_D, width=36)
    for x, y, r in ((sx, sy, 19), (ex, ey, 19)): d.ellipse([x-r, y-r, x+r, y+r], fill=KID_D)
    d.ellipse([wx-18, wy-18, wx+18, wy+18], fill=SKIN)
    if s0 is not None and s0 <= t <= s0+1.1:          # 작은 '엣취!'와 공기 방울
        a = 1-max(0, (t-s0-0.7)/0.4)
        c = tuple(int(255-(255-v)*a) for v in (232, 150, 120))
        d.text((KX-150, hy-70), '엣취!', font=FSN, fill=c, anchor='mm')
        for j, (ox, oy, r) in enumerate(((-96, 10, 8), (-120, -14, 11), (-148, -40, 14))):
            cc = tuple(int(255-(255-v)*a) for v in (140, 160, 210))
            d.ellipse([KX+ox-r, hy+oy-r, KX+ox+r, hy+oy+r], outline=cc, width=5)


def dad(d, t):
    sitter(d, DX, 610, 1.0, DAD_SHIRT, 84, 'smile')
    for on_, dur in ((T_SLOW, 1.4), (T_NORM, 1.0), (T_AGAIN, 1.0)):
        speak_mark(d, DX+110, 540, t, on_, on_+dur)


def mom(d, t):
    cx = MX
    d.rounded_rectangle([cx-86, 450, cx+86, 610], radius=40, fill=HAIR)
    for dx in (-28, 28):
        d.rounded_rectangle([cx+dx-22, 800, cx+dx+22, 975], radius=20, fill=PANTS)
        d.ellipse([cx+dx-28, 962, cx+dx+28, 990], fill=SKIN)
    d.rounded_rectangle([cx-80, 600, cx+80, 820], radius=54, fill=MOM_SHIRT)
    hold = t >= T_MOM-0.8
    d.rounded_rectangle([cx+62, 620, cx+98, 740], radius=18, fill=MOM_SHIRT)   # 오른팔(화면 오른쪽) 아래로
    d.ellipse([cx+63, 728, cx+97, 762], fill=SKIN)
    if hold:                                                                     # 왼팔 앞으로 굽혀 휴지 상자
        d.line([cx-70, 630, cx-96, 720], fill=MOM_SHIRT, width=38)
        d.ellipse([cx-89, 611, cx-51, 649], fill=MOM_SHIRT)
        bx, by = cx-150, 720
        d.rounded_rectangle([bx-56, by-34, bx+56, by+34], radius=10, fill=(255, 255, 255), outline=(200, 190, 210), width=4)
        d.ellipse([bx-26, by-14, bx+26, by+4], fill=(232, 226, 240))
        d.polygon([(bx-16, by-8), (bx+16, by-8), (bx+8, by-52), (bx-10, by-46)], fill=(255, 255, 255), outline=(214, 206, 222))
        d.ellipse([cx-118, 702, cx-84, 736], fill=SKIN)
    else:
        d.rounded_rectangle([cx-98, 620, cx-62, 740], radius=18, fill=MOM_SHIRT)
        d.ellipse([cx-97, 728, cx-63, 762], fill=SKIN)
    face(d, cx, 515, 76, 0, mood='smile')
    speak_mark(d, cx-100, 500, t, T_MOM, T_MOM+1.1)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    room(d)
    d.text((W/2, 64), '저녁 거실, 블록 놀이하다', font=FTI, fill=TXT, anchor='mm')
    dad(d, t); mom(d, t); kid(d, t)
    card(im, EN, KO, 186, min(1, max(0, (t-T_SLOW+0.4)/0.5)), min(1, max(0, (t-3.4)/0.6)))
    if t >= T_MOM:
        b = min(1, (t-T_MOM)/0.4)
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        w = dl.textlength(REPLY, font=FSM); cx = min(MX-20, W-w/2-50)
        dl.rounded_rectangle([cx-w/2-30, 372, cx+w/2+30, 426], radius=28, fill=(255, 255, 255, int(230*b)), outline=(240, 196, 200, int(255*b)), width=4)
        dl.text((cx, 399), REPLY, font=FSM, fill=TXT+(int(255*b),), anchor='mm')
        im.paste(Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB'))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_MOM, tts(REPLY, MOM, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('bless_you', scene, TOTAL, clips, out, preview=pv, preview_times=(1.1, 5.2, 7.7, 13.5))
