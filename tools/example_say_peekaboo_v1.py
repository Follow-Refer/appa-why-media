"""appa say: "Peekaboo, I see you!"(거실 매트, 까꿍 놀이). 한 장면 안에서만: 매트에 누운 둘째, 옆에 앉은 첫째,
아빠가 두 손으로 얼굴을 가렸다가 짠 하고 연다(세 번). 세 번째에 아기가 웃으며 발을 버둥거린다.
소리: 아빠 목소리로 천천히 → 보통 속도 → (아기가 웃을 때) 한 번 더. 아이 목소리는 합성하지 않는다. 마지막 3초 멈춤.
팔은 두 마디(어깨-팔꿈치-손) 같은 길이로 계산해서 늘어나지 않게 한다.
사용: python3 example_say_peekaboo_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
import say
say.FEN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 76, index=1)
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (236, 230, 242); FLOOR = (226, 214, 200); MAT = (214, 232, 244)
DAD_SHIRT = (160, 200, 170); KID_SHIRT = (246, 214, 140); PANTS = (150, 170, 210); EDGE = (222, 186, 160)
ONESIE = (250, 236, 240); BLANKET = (196, 208, 232)

EN, KO = "Peekaboo, I see you!", '까꿍, 보인다!'
T_SLOW, T_NORM, T_AGAIN = 2.2, 5.6, 9.0       # 손을 여는 순간 = 말 시작
COVERS = [(0.5, 1.3), (4.4, 5.2), (7.8, 8.6)]  # 가리기 시작, 완전히 가림
OPEN_DUR = 0.4
TOTAL = 15.0
GY = 960
DX, HY = 790, 470                               # 아빠 머리 중심
KX = 430


def cover_k(t):
    """0=손 열림(얼굴 옆), 1=손으로 얼굴 가림."""
    k = 0.0
    for (c0, c1), op in zip(COVERS, (T_SLOW, T_NORM, T_AGAIN)):
        if c0 <= t < op:
            k = ease((t-c0)/(c1-c0))
        elif op <= t < op+OPEN_DUR:
            k = 1-ease((t-op)/OPEN_DUR)
    return k


def ik(sx, sy, hx, hy, L, side):
    """어깨(sx,sy)에서 손(hx,hy)까지, 두 마디 길이 L. side=-1 왼쪽 팔은 팔꿈치가 바깥(왼쪽)으로."""
    dx, dy = hx-sx, hy-sy; dist = min(math.hypot(dx, dy), 2*L-1)
    mx, my = sx+dx/2, sy+dy/2
    h = math.sqrt(max(0, L*L-(dist/2)**2))
    nx, ny = -dy/ (math.hypot(dx, dy) or 1), dx/(math.hypot(dx, dy) or 1)
    ex, ey = mx+nx*h, my+ny*h
    if (ex-sx)*side < 0:
        ex, ey = mx-nx*h, my-ny*h
    return ex, ey


def dad(d, t):
    cx = DX
    d.ellipse([cx-170, GY-90, cx+170, GY+10], fill=PANTS)                        # 책상다리
    d.ellipse([cx-178, GY-46, cx-128, GY-6], fill=SKIN); d.ellipse([cx+128, GY-46, cx+178, GY-6], fill=SKIN)
    d.rounded_rectangle([cx-100, HY+82, cx+100, GY-50], radius=70, fill=DAD_SHIRT)
    face(d, cx, HY, 92, 0, mood='smile')
    k = cover_k(t)
    for side in (-1, 1):
        sx, sy = cx+side*84, HY+130
        ox, oy = cx+side*140, HY+40                                               # 열림: 얼굴 옆 손바닥
        gx, gy = cx+side*34, HY+4                                                 # 가림: 눈 위
        hx, hy = ox+(gx-ox)*k, oy+(gy-oy)*k
        ex, ey = ik(sx, sy, hx, hy, 105, side)
        d.line([sx, sy, ex, ey], fill=DAD_SHIRT, width=40)
        d.ellipse([ex-20, ey-20, ex+20, ey+20], fill=DAD_SHIRT)
        d.line([ex, ey, hx, hy], fill=DAD_SHIRT, width=36)
        d.ellipse([hx-34, hy-38, hx+34, hy+38], fill=SKIN, outline=EDGE, width=3)
    for on, dur in ((T_SLOW, 2.6), (T_NORM, 1.8), (T_AGAIN, 1.8)):
        speak_mark(d, cx+190, HY+20, t, on+0.1, on+dur)


def kid(d, t):
    """매트 옆에 앉아 아빠 쪽을 보는 첫째. 팔은 무릎 위로 짧게."""
    cx = KX
    d.rounded_rectangle([cx-20, GY-50, cx+110, GY-6], radius=22, fill=PANTS)
    d.ellipse([cx+92, GY-50, cx+138, GY-6], fill=SKIN)
    d.rounded_rectangle([cx-56, GY-220, cx+56, GY-30], radius=44, fill=KID_SHIRT)
    for dx in (-1, 1):
        d.line([cx+dx*40, GY-190, cx+dx*40+26, GY-110], fill=KID_SHIRT, width=30)
        d.ellipse([cx+dx*40+8, GY-128, cx+dx*40+44, GY-92], fill=SKIN)
    mood = 'wow' if any(op <= t < op+1.0 for op in (T_SLOW, T_NORM)) else 'smile'
    face(d, cx, GY-290, 70, 0, mood=mood)


def baby(d, t):
    """매트에 누운 둘째(머리 오른쪽). 세 번째 까꿍 뒤 웃으며 발을 버둥."""
    bx, by = 250, GY-40
    happy = t >= T_AGAIN+0.3
    kick = math.sin((t-T_AGAIN)*7)*14 if T_AGAIN+0.3 <= t < T_AGAIN+3.3 else 0
    d.ellipse([40+kick*0.3, by-24-kick, 92+kick*0.3, by+8-kick], fill=SKIN)       # 발 두 개
    d.ellipse([46-kick*0.3, by-2+kick*0.6, 98-kick*0.3, by+30+kick*0.6], fill=SKIN)
    d.rounded_rectangle([80, by-44, 210, by+36], radius=38, fill=ONESIE)
    d.rounded_rectangle([86, by-30, 170, by+36], radius=30, fill=BLANKET)
    face(d, bx, by-14, 56, 0, mood='smile' if happy else 'flat', baby=True)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    d.rectangle([0, 760, W, H], fill=FLOOR)
    d.rounded_rectangle([20, GY-120, 600, GY+60], radius=30, fill=MAT)
    baby(d, t); kid(d, t); dad(d, t)
    d.text((W/2, 64), '거실 매트, 까꿍 놀이', font=FTI, fill=TXT, anchor='mm')
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 190, a, min(1, max(0, (t-3.6)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('peekaboo', scene, TOTAL, clips, out, preview=pv, preview_times=(1.6, 3.0, 9.8, 14.0))
