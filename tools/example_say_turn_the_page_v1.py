"""appa say: "Turn the page."(잠자리, 그림책 읽기). 한 장면 안에서만: 아빠와 첫째가 이불 위에 엎드려 그림책을 본다.
아빠가 천천히 → 보통 속도로 말하면 첫째가 책장을 넘긴다(해 → 꽃). 한 번 더 말하면 또 넘겨 밤 그림이 나오고 "The end."
두 사람이 우리를 보고 있으므로 책장은 화면 왼쪽(읽는 사람의 오른쪽)에서 오른쪽으로 넘어간다.
그림은 거꾸로 봐도 같은 것(해·공·꽃·달·별)만 그린다. 아이 목소리는 합성하지 않는다. 마지막 3초 이상 멈춤.
사용: python3 example_say_turn_the_page_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (228, 224, 240); BED = (214, 224, 240); BED_D = (196, 208, 230)
HEAD = (222, 200, 172); PILLOW = (250, 246, 240); BLANKET = (246, 226, 190); BLANKET_D = (234, 210, 168)
DAD_SHIRT = (160, 190, 170); DAD_D = (140, 172, 152); KID_SHIRT = (246, 200, 150); KID_D = (234, 184, 132)
PAPER = (255, 253, 247); COVER = (232, 170, 150); NIGHT = (120, 132, 186); YEL = (246, 214, 140)

EN, KO = 'Turn the page.', '책장 넘겨 봐'
T_SLOW, T_NORM, T_AGAIN, T_END = 2.2, 4.7, 9.0, 12.1
FLIPS = ((6.0, 7.8), (10.1, 11.7))
TOTAL = 16.2
BX, BT, BB, PW = 540, 800, 1010, 262        # 책 가운데·위·아래·한 쪽 너비
KX, DX = 350, 730


def star(d, x, y, r, sx, c):
    d.polygon([(x+sx*(r if i % 2 == 0 else r*0.45)*math.sin(i*math.pi/5), y-(r if i % 2 == 0 else r*0.45)*math.cos(i*math.pi/5)) for i in range(10)], fill=c)


def el(d, x, y, r, sx, c): d.ellipse([x-r*max(sx, .02), y-r, x+r*max(sx, .02), y+r], fill=c)


def picture(d, x, y, sx, n, right):
    if n == 0 and right:                       # 공
        for r, c in ((66, (236, 170, 150)), (46, PAPER), (26, (150, 180, 220))): el(d, x, y, r, sx, c)
    elif n == 1 and right:                     # 큰 꽃 한 송이
        for a in range(6):
            q = a*math.pi/3; el(d, x+sx*48*math.cos(q), y+48*math.sin(q), 32, sx, (190, 206, 240))
        el(d, x, y, 28, sx, YEL)
    elif n == 0:
        for a in range(8):
            q = a*math.pi/4; el(d, x+sx*72*math.cos(q), y+72*math.sin(q), 10, sx, YEL)
        el(d, x, y, 50, sx, YEL)
    elif n == 1:
        for c in ((-60, -30), (66, 34), (0, 0)):
            r = 24 if c != (0, 0) else 34
            for a in range(6):
                q = a*math.pi/3; el(d, x+sx*(c[0]+r*math.cos(q)), y+c[1]+r*math.sin(q), r*0.55, sx, (244, 190, 196) if r > 30 else (190, 206, 240))
            el(d, x+sx*c[0], y+c[1], r*0.5, sx, YEL)
    else:
        if right: star(d, x, y, 34, sx, YEL)
        else: el(d, x, y, 48, sx, (252, 238, 190))
        for c in ((-86, -56), (80, -50), (-76, 56), (88, 54)): star(d, x+sx*c[0], y+c[1], 18, sx, YEL)


def leaf(d, sx, n, lift=0):
    """sx: -1(왼쪽 완전히 펼침) ~ 1(오른쪽). lift: 넘어가는 동안 바깥쪽 모서리가 살짝 들림."""
    x1 = BX+PW*sx
    d.polygon([(BX, BT), (x1, BT-lift), (x1, BB-lift), (BX, BB)], fill=NIGHT if n == 2 else PAPER, outline=(222, 214, 204))
    picture(d, BX+PW*sx/2, (BT+BB)/2-lift/2, abs(sx), n, sx > 0)


def book(d, t):
    n = sum(t >= b for a, b in FLIPS)
    cur = next(((i, ease((t-a)/(b-a))) for i, (a, b) in enumerate(FLIPS) if a <= t < b), None)
    d.rounded_rectangle([BX-PW-14, BT-10, BX+PW+14, BB+14], radius=14, fill=COVER)
    if cur is None:
        leaf(d, -1, n); leaf(d, 1, n)
    else:
        i, k = cur; c = -math.cos(math.pi*k)
        leaf(d, -1, i+1); leaf(d, 1, i)
        leaf(d, c, i if c < 0 else i+1, 46*math.sin(math.pi*k))
    d.line([BX, BT, BX, BB], fill=(214, 204, 194), width=4)
    return cur


def arm(d, x0, y0, x1, y1, c):
    d.line([x0, y0, x1, y1], fill=c, width=44)
    for x, y in ((x0, y0), (x1, y1)): d.ellipse([x-22, y-22, x+22, y+22], fill=c)


def hand(d, x, y): d.ellipse([x-21, y-21, x+21, y+21], fill=SKIN)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    d.text((W/2, 64), '잠자리, 그림책 읽기', font=FTI, fill=TXT, anchor='mm')
    d.rounded_rectangle([70, 400, 1010, 800], radius=50, fill=HEAD)
    d.rectangle([0, 660, W, H], fill=BED); d.line([0, 660, W, 660], fill=BED_D, width=5)
    nod = 4*math.sin(t*1.6) if t < T_END+1 else 4*math.sin((T_END+1)*1.6)
    # 엎드린 몸(이불 덮은 등이 뒤로 보임)
    d.rounded_rectangle([KX-120, 590, KX+120, 790], radius=90, fill=BLANKET)
    d.rounded_rectangle([DX-160, 550, DX+160, 790], radius=110, fill=BLANKET_D)
    d.rounded_rectangle([KX-84, 690, KX+84, 800], radius=48, fill=KID_SHIRT)
    d.rounded_rectangle([DX-116, 676, DX+116, 800], radius=56, fill=DAD_SHIRT)
    cur = book(d, t)
    # 아빠 손은 책 위쪽 모서리에 얹음
    arm(d, DX+96, 730, DX+92, 790, DAD_D); hand(d, DX+78, 812)
    arm(d, DX-84, 736, DX-92, 776, DAD_D); hand(d, DX-96, 796)
    # 첫째: 왼손은 책 옆, 책장은 화면 왼쪽 팔로 넘김
    arm(d, KX+66, 744, KX+78, 776, KID_D); hand(d, KX+80, 796)
    hx, hy = KX-64, 806
    if cur:
        k = cur[1]
        if k < 0.5: q = k/0.5; hx += 150*q; hy -= 30*math.sin(math.pi*q/2)
        else: q = (k-0.5)/0.5; hx += 150*(1-q); hy -= 30*math.cos(math.pi*q/2)
    arm(d, KX-66, 744, (KX-66)*0.45+hx*0.55, 744*0.4+hy*0.6-6, KID_D); hand(d, hx, hy)
    happy = FLIPS[0][1]-0.4 < t < FLIPS[0][1]+0.9 or FLIPS[1][1]-0.4 < t < FLIPS[1][1]+0.5
    face(d, KX, 622+nod, 84, 0, 'wow' if happy else 'smile')
    face(d, DX, 584-nod*0.6, 98, 0, 'smile')
    for on, dur in ((T_SLOW, 1.4), (T_NORM, 1.0), (T_AGAIN, 1.0), (T_END, 0.8)):
        speak_mark(d, DX+120, 590, t, on, on+dur)
    card(im, EN, KO, 210, min(1, max(0, (t-T_SLOW+0.4)/0.5)), min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_END, tts('The end.', DAD, 0.9))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('turn_the_page', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 6.7, 8.5, 15.0))
