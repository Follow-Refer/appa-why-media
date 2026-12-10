"""appa say: "Here we go!"(놀이터, 그네 타기). 한 장면 안에서만: 아빠가 그네에 앉은 첫째를 뒤로 살짝 당겨 잡고 있다가
"Here we go!" 하고 놓아 주면 그네가 앞뒤로 흔들린다.
소리: 아빠 목소리로 천천히 → 보통 속도 → (그네를 놓을 때) 한 번 더. 아이 목소리는 합성하지 않는다. 마지막 3초 멈춤.
사용: python3 example_say_here_we_go_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); SKY = (222, 232, 244); HILL = (196, 222, 200); SAND = (240, 226, 200); SAND_D = (226, 210, 182)
FRAME = (196, 208, 232); FRAME_D = (170, 186, 218); ROPE = (150, 140, 160); SEAT = (232, 150, 120)
DAD_SHIRT = (160, 200, 170); KID_SHIRT = (246, 214, 140); PANTS = (150, 170, 210)
TREE = (170, 206, 176); TRUNK = (196, 170, 150)

EN, KO = 'Here we go!', '자, 간다!'
T_SLOW, T_NORM, T_AGAIN = 2.2, 4.8, 7.6
T_REL = 7.8                  # 아빠가 그네를 놓는 순간
TOTAL = 15.0
PX, PY, L = 520, 400, 390    # 그네 축, 줄 길이
A0 = math.radians(24)        # 뒤로 당긴 각도(아빠 쪽)
DX = 880; GY = 1010


def angle(t):
    if t < T_REL:
        return A0
    u = t-T_REL
    a = A0*math.cos(2*math.pi*u/2.6)*math.exp(-0.32*u)
    return a*(1-ease((t-10.8)/1.4))


def seat_pos(t):
    a = angle(t)
    return PX+L*math.sin(a), PY+L*math.cos(a)


def backdrop(d):
    d.rectangle([0, 0, W, 780], fill=SKY)
    d.ellipse([-200, 640, 700, 980], fill=HILL); d.ellipse([500, 660, 1300, 980], fill=HILL)
    d.rectangle([70, 560, 94, 820], fill=TRUNK); d.ellipse([0, 430, 165, 600], fill=TREE)
    d.rectangle([0, 820, W, H], fill=SAND)
    for x in range(40, W, 160):
        d.arc([x, 900, x+70, 930], 200, 340, fill=SAND_D, width=5)
    # 그네 틀(A자 다리 + 윗막대)
    for x0, x1 in ((PX-250, PX-190), (PX+250, PX+190)):
        d.line([x1, PY-10, x0, 960], fill=FRAME_D, width=26)
    d.rounded_rectangle([PX-290, PY-30, PX+290, PY+10], radius=20, fill=FRAME)


def swing_and_kid(im, t):
    """그네 줄·좌석·첫째를 멈춘 자세로 따로 그린 뒤 축을 중심으로 통째로 돌린다(팔다리가 늘어나지 않게)."""
    a = angle(t)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    sx, sy = PX, PY+L
    for dx in (-72, 72):
        d.line([PX+dx, PY, sx+dx, sy], fill=ROPE+(255,), width=9)
    d.rounded_rectangle([sx-120, sy-40, sx+10, sy+4], radius=20, fill=PANTS)       # 허벅지(앞으로)
    d.rounded_rectangle([sx-124, sy-30, sx-82, sy+86], radius=20, fill=PANTS)     # 종아리
    d.ellipse([sx-142, sy+72, sx-82, sy+108], fill=SKIN)
    d.rounded_rectangle([sx-58, sy-190, sx+58, sy-10], radius=44, fill=KID_SHIRT)
    d.rounded_rectangle([sx-92, sy-12, sx+92, sy+14], radius=12, fill=SEAT)
    for dx in (-1, 1):                                                              # 짧은 팔: 어깨 → 옆 줄
        d.line([sx+dx*40, sy-160, sx+dx*72, sy-120], fill=KID_SHIRT, width=30)
        d.ellipse([sx+dx*72-20, sy-140, sx+dx*72+20, sy-100], fill=SKIN)
    mood = 'wow' if T_REL < t < 10.5 else 'smile'
    face(d, sx, sy-250, 70, 0, mood=mood)
    lay = lay.rotate(math.degrees(a), center=(PX, PY), resample=Image.BICUBIC)
    im.paste(Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB'))
    def rot(x, y):
        x -= PX; y -= PY
        return PX+x*math.cos(a)+y*math.sin(a), PY-x*math.sin(a)+y*math.cos(a)
    return rot(sx+60, sy-90), rot(sx, sy)


def arm(d, sx, sy, hx, hy, col):
    d.line([sx, sy, hx, hy], fill=col, width=40)
    d.ellipse([sx-20, sy-20, sx+20, sy+20], fill=col)
    d.ellipse([hx-23, hy-22, hx+23, hy+22], fill=SKIN)


def dad(d, t, back):
    cx = DX
    for dx in (-36, 36):
        d.rounded_rectangle([cx+dx-28, 760, cx+dx+28, GY], radius=26, fill=PANTS)
        d.ellipse([cx+dx-32, GY-20, cx+dx+32, GY+12], fill=SKIN)
    d.rounded_rectangle([cx-100, 520, cx+100, 780], radius=70, fill=DAD_SHIRT)
    arm(d, cx+90, 550, cx+116, 720, DAD_SHIRT)                       # 오른팔: 몸 옆
    if t < T_REL:                                                     # 왼손: 첫째 등을 잡고 있음
        arm(d, cx-88, 560, back[0]+6, back[1], DAD_SHIRT)
    else:                                                             # 놓은 뒤: 손을 살짝 앞으로 든 채
        k = ease((t-T_REL)/0.6)
        arm(d, cx-88, 560, cx-150+30*k, 650+60*k, DAD_SHIRT)
    face(d, cx, 430, 92, 0, mood='smile')
    for on, dur in ((T_SLOW, 1.4), (T_NORM, 1.0), (T_AGAIN, 1.0)):
        if on <= t <= on+dur:
            for j in range(3):
                r = 18+j*16+6*math.sin((t-on)*8-j)
                d.arc([cx+124-r, 430-r, cx+124+r, 430+r], -40, 40, fill=(232, 150, 120), width=6)


def scene(t):
    im = Image.new('RGB', (W, H), SKY); d = ImageDraw.Draw(im)
    backdrop(d)
    d.text((W/2, 64), '놀이터, 그네 타기', font=FTI, fill=TXT, anchor='mm')
    back, (sx, sy) = swing_and_kid(im, t)
    d = ImageDraw.Draw(im)
    dad(d, t, back)
    if T_REL < t < 10.5:                                              # 그네가 움직이는 동안 작은 바람 줄
        b = 1-ease((t-9.5)/1.0)
        c = tuple(int(255-(255-v)*b) for v in (140, 160, 210))
        for j in range(2):
            y = sy-120+j*50
            d.line([sx+90, y, sx+140, y], fill=c, width=6)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 190, a, min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('here_we_go', scene, TOTAL, clips, out, preview=pv, preview_times=(1.0, 5.5, 8.9, 13.5))
