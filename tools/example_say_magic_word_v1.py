"""appa say: "What's the magic word?"(간식 시간, 귤). 한 장면 안에서만:
거실 낮은 상 위에 귤 바구니. 첫째가 "줘!" 하듯 손부터 내민다.
아빠가 말한다(천천히 한 번, 보통 속도로 한 번). 첫째가 손을 거두고 생각하다 다시 내밀 때 한 번 더.
첫째 말풍선 "Please!"(글자만, 아이 목소리는 합성하지 않음) → 엄마가 귤 한 개를 건네며 "Here you go."
첫째가 귤을 들고 웃는다. 아기는 왼쪽 앞 바운서에서 본다. 마지막 3초 이상 멈춤. 팔은 몸 크기에 맞게 짧게.
사용: python3 example_say_magic_word_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face
import say
say.FEN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 80, index=1)
FB = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 46, index=1)

SKIN = (250, 226, 200); WALL = (240, 234, 226); FLOOR = (226, 214, 236); FLOOR_D = (212, 198, 224)
DAD_SHIRT = (160, 190, 210); DAD_D = (140, 172, 194); MOM_SHIRT = (236, 196, 210); MOM_D = (222, 176, 194)
KID_SHIRT = (246, 214, 140); KID_D = (232, 196, 120)
TABLE = (222, 196, 170); TABLE_D = (200, 172, 146)
BOWL = (214, 232, 244); BOWL_D = (180, 204, 226)
ORANGE = (246, 180, 110); ORANGE_D = (230, 160, 92); LEAF = (160, 200, 170)
BOUNCER = (250, 230, 200); BOUNCER_D = (236, 212, 180); BABY = (214, 226, 246)

EN, KO = "What's the magic word?", '마법의 말이 뭐더라?'
T_SLOW, T_NORM, T_AGAIN = 2.2, 4.9, 7.6
T_PLEASE = 9.3
G0, G1, G2 = 10.0, 10.9, 11.6     # 엄마 손: 바구니 → 건넴 → 첫째 손에
T_MOM = 10.5
TOTAL = 16.0
FREEZE = TOTAL-3.2
DX, KX, MX = 220, 540, 870
BX, BY = 760, 742                 # 바구니 위치(상 위)
TOP = 770                         # 상 윗면 y


def lerp(a, b, k): return a+(b-a)*k


def arm(d, x0, y0, x1, y1, c, w=38):
    d.line([x0, y0, x1, y1], fill=c, width=w)
    for x, y in ((x0, y0), (x1, y1)): d.ellipse([x-w/2, y-w/2, x+w/2, y+w/2], fill=c)


def hand(d, x, y, r=19): d.ellipse([x-r, y-r, x+r, y+r], fill=SKIN)


def tangerine(d, x, y, r=26):
    d.ellipse([x-r, y-r, x+r, y+r], fill=ORANGE, outline=ORANGE_D, width=3)
    d.ellipse([x-6, y-r-6, x+10, y-r+6], fill=LEAF)


def bubble(im, x, y, text, col, a):
    if a <= 0: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    w = ld.textlength(text, font=FB)
    ld.rounded_rectangle([x-w/2-30, y-30, x+w/2+30, y+30], radius=30, fill=(255, 255, 255, int(235*a)), outline=col+(int(255*a),), width=5)
    ld.text((x, y), text, font=FB, fill=TXT+(int(255*a),), anchor='mm')
    im.paste(Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB'))


def scene(t):
    tt = min(t, FREEZE)
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    d.rectangle([0, 900, W, H], fill=FLOOR); d.line([0, 900, W, 900], fill=FLOOR_D, width=4)
    d.rounded_rectangle([780, 380, 1000, 560], radius=12, fill=(214, 232, 244), outline=(226, 212, 196), width=10)  # 창문
    d.text((W/2, 64), '간식 시간, 귤 앞에서', font=FTI, fill=TXT, anchor='mm')
    sway = 4*math.sin(tt*1.5)

    # 아빠(왼쪽, 앉음) / 엄마(오른쪽, 앉음) / 첫째(가운데, 서 있음) — 상 뒤
    d.rounded_rectangle([DX-112, 610, DX+112, 880], radius=64, fill=DAD_SHIRT)
    face(d, DX, 530+sway*0.4, 88, 0, 'smile')
    d.rounded_rectangle([MX-100, 620, MX+100, 880], radius=60, fill=MOM_SHIRT)
    face(d, MX, 548-sway*0.4, 82, 0, 'smile', hair=(110, 84, 74))
    d.rounded_rectangle([KX-84, 600, KX+84, 860], radius=40, fill=KID_SHIRT)
    think = T_NORM+0.6 < tt < T_AGAIN+0.4
    kid_mood = 'wow' if think else 'smile'
    face(d, KX, 520, 76, 0, kid_mood)

    # 상
    d.rounded_rectangle([300, TOP, 1040, TOP+40], radius=14, fill=TABLE)
    d.rectangle([340, TOP+40, 372, 900], fill=TABLE_D); d.rectangle([968, TOP+40, 1000, 900], fill=TABLE_D)
    # 바구니 + 귤
    d.chord([BX-90, BY-40, BX+90, BY+60], 0, 180, fill=BOWL, outline=BOWL_D, width=4)
    for ox, oy in ((-50, -2), (0, -14), (48, -2), (-24, -34), (26, -34)):
        if (ox, oy) == (26, -34) and tt >= G0: continue      # 엄마가 집어 간 귤
        tangerine(d, BX+ox, BY+oy, 24)

    # 첫째 오른손: 내밀기(0~2.2) → 거둠 → 다시 내밀기(7.4~) → 귤 받음
    rest = (KX+70, 700); reach = (KX+150, TOP-30)
    if tt < 0.6: q = ease(tt/0.6); kh = (lerp(rest[0], reach[0], q), lerp(rest[1], reach[1], q))
    elif tt < T_SLOW+0.4: kh = reach
    elif tt < T_SLOW+1.2: q = ease((tt-T_SLOW-0.4)/0.8); kh = (lerp(reach[0], rest[0], q), lerp(reach[1], rest[1], q))
    elif tt < T_AGAIN-0.2: kh = rest
    elif tt < T_AGAIN+0.6: q = ease((tt-T_AGAIN+0.2)/0.8); kh = (lerp(rest[0], reach[0], q), lerp(rest[1], reach[1], q))
    elif tt < G2+0.3: kh = reach
    else: q = ease((tt-G2-0.3)/0.7); kh = (lerp(reach[0], KX+40, q), lerp(reach[1], 690, q))
    arm(d, KX+70, 640, lerp(KX+70, kh[0], .6), lerp(640, kh[1], .6), KID_D, 30); hand(d, *kh, r=16)
    arm(d, KX-70, 640, KX-84, 730, KID_D, 30); hand(d, KX-84, 740, 16)

    # 엄마 왼손: 쉼 → 바구니 귤 집기 → 첫째 손으로
    m_rest = (MX-80, 740); m_pick = (BX+26, BY-34); m_give = (reach[0]+34, reach[1]-6)
    if tt < G0-0.5: mh = m_rest; carry = False
    elif tt < G0: q = ease((tt-G0+0.5)/0.5); mh = (lerp(m_rest[0], m_pick[0], q), lerp(m_rest[1], m_pick[1], q)); carry = False
    elif tt < G1: q = ease((tt-G0)/(G1-G0)); mh = (lerp(m_pick[0], m_give[0], q), lerp(m_pick[1], m_give[1], q)); carry = True
    elif tt < G2: mh = m_give; carry = True
    else: q = ease((tt-G2)/0.6); mh = (lerp(m_give[0], m_rest[0], q), lerp(m_give[1], m_rest[1], q)); carry = False
    arm(d, MX-88, 660, lerp(MX-88, mh[0], .55), lerp(660, mh[1], .55), MOM_D, 34)
    if carry: tangerine(d, mh[0], mh[1]-24, 24)
    hand(d, *mh, r=18)
    arm(d, MX+88, 660, MX+98, 760, MOM_D, 34); hand(d, MX+98, 770, 18)
    if tt >= G2: tangerine(d, kh[0], kh[1]-24, 24)     # 첫째 손 위 귤

    # 아빠 손: 상 위에 편하게
    arm(d, DX+96, 670, DX+140, 740, DAD_D); hand(d, DX+150, 752)
    arm(d, DX-96, 670, DX-104, 790, DAD_D); hand(d, DX-104, 800)

    # 아기 바운서(왼쪽 앞 바닥)
    d.rounded_rectangle([40, 930, 420, 1060], radius=50, fill=BOUNCER, outline=BOUNCER_D, width=6)
    face(d, 120, 980, 44, 0, 'wow' if G0 < tt < G2+0.8 else 'smile', baby=True)
    d.rounded_rectangle([170, 950, 360, 1020], radius=34, fill=BABY)
    kick = 7*math.sin(tt*3)
    d.ellipse([360, 950+kick, 390, 980+kick], fill=BABY); d.ellipse([360, 990-kick, 390, 1020-kick], fill=BABY)

    for on, dur in ((T_SLOW, 2.0), (T_NORM, 1.5), (T_AGAIN, 1.5)):
        speak_mark(d, DX+118, 470, t, on, on+dur)
    speak_mark(d, MX-108, 490, t, T_MOM, T_MOM+1.0)
    if t >= T_PLEASE:
        bubble(im, KX, 398, 'Please!', KID_D, min(1, (t-T_PLEASE)/0.4)); d = ImageDraw.Draw(im)
    if t >= T_MOM:
        bubble(im, 856, 420, 'Here you go.', MOM_D, min(1, (t-T_MOM)/0.4)); d = ImageDraw.Draw(im)
    card(im, EN, KO, 196, min(1, max(0, (t-T_SLOW+0.4)/0.5)), min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_MOM, tts('Here you go.', MOM, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('magic_word', scene, TOTAL, clips, out, preview=pv, preview_times=(1.0, 6.0, 11.2, 15.0))
