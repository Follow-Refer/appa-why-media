"""appa say: "Time to brush your teeth."(저녁, 세면대 앞). 한 장면 안에서만: 세면대 앞에 아빠와 첫째가 나란히 서 있고,
컵에 칫솔 두 개. 아빠가 말하고, 세 번째에 둘이 칫솔을 집어 들고 나란히 이를 닦는다(칫솔이 입 앞에서 좌우로).
소리: 아빠 목소리로 천천히 → 보통 속도 → (칫솔을 집을 때) 한 번 더. 아이 목소리는 합성하지 않는다.
팔은 두 마디 같은 길이로 계산해서 늘어나지 않게 한다. 마지막 3초 멈춤.
사용: python3 example_say_brush_your_teeth_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
import say
from example_yawn_catch_v5 import face
from example_say_have_a_bite_v1 import arm
say.FEN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 62, index=1)

SKIN = (250, 226, 200); WALL = (232, 240, 244); TILE = (214, 228, 236); FLOOR = (222, 210, 196)
SINK = (250, 250, 252); SINK_D = (214, 220, 230); MIRROR = (226, 236, 246); FRAME = (200, 214, 228)
DAD_SHIRT = (160, 190, 170); KID_SHIRT = (246, 200, 150)
CUP = (246, 214, 140); BR1 = (140, 160, 210); BR2 = (232, 150, 120); FOAM = (255, 255, 255)

EN, KO = 'Time to brush your teeth.', '이 닦을 시간이야.'
T_SLOW, T_NORM, T_AGAIN = 2.2, 5.6, 8.8
PICK = (8.6, 9.8)       # 칫솔을 컵에서 입 앞으로
BRUSH = (10.0, 12.0)    # 좌우로 닦기
TOTAL = 15.0
TOP = 800               # 세면대 윗면
DX, DHY = 360, 470      # 아빠 머리
KX, KHY = 720, 560      # 첫째 머리(발판 위)
CUPX, CUPY = 540, TOP-60


def brush(d, x, y, x2, y2, col):
    """칫솔: 손잡이(x,y)→머리(x2,y2), 머리는 흰 솔."""
    d.line([x, y, x2, y2], fill=col, width=16)
    d.ellipse([x2-14, y2-14, x2+14, y2+14], fill=FOAM, outline=SINK_D, width=3)


def forearm(d, ex, ey, hx, hy, col):
    """접은 팔: 몸 옆 팔꿈치(ex,ey)에서 손까지 아래팔만(위팔은 몸에 붙어 안 보임)."""
    d.ellipse([ex-20, ey-20, ex+20, ey+20], fill=col)
    d.line([ex, ey, hx, hy], fill=col, width=36)
    d.ellipse([hx-28, hy-28, hx+28, hy+28], fill=SKIN, outline=(222, 186, 160), width=3)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    for yy in range(640, 900, 60):
        d.line([0, yy, W, yy], fill=TILE, width=3)
    d.rectangle([0, 900, W, H], fill=FLOOR)
    d.text((W/2, 64), '저녁, 세면대 앞', font=FTI, fill=TXT, anchor='mm')
    # 거울(머리 뒤 벽)
    d.rounded_rectangle([200, 330, 880, 640], radius=40, fill=MIRROR, outline=FRAME, width=8)
    d.line([760, 360, 840, 440], fill=(244, 248, 252), width=10)
    # 몸통(세면대 뒤)
    d.rounded_rectangle([DX-110, DHY+80, DX+110, TOP+40], radius=70, fill=DAD_SHIRT)
    d.rounded_rectangle([KX-80, KHY+64, KX+80, TOP+40], radius=56, fill=KID_SHIRT)
    b = ease((t-BRUSH[0])/0.3)*(1-ease((t-BRUSH[1])/0.3))
    wig = math.sin((t-BRUSH[0])*14)*24*b if BRUSH[0] <= t <= BRUSH[1]+0.3 else 0
    face(d, DX, DHY, 92, 0, mood='wow' if BRUSH[0] <= t <= BRUSH[1] else 'smile')
    face(d, KX, KHY, 72, 0, mood='wow' if BRUSH[0] <= t <= BRUSH[1] else 'smile')
    # 세면대
    d.rounded_rectangle([100, TOP, W-100, TOP+60], radius=24, fill=SINK, outline=SINK_D, width=4)
    d.rectangle([150, TOP+60, W-150, 900], fill=SINK_D)
    # 컵(두 사람 사이)
    d.rounded_rectangle([CUPX-32, CUPY, CUPX+32, TOP], radius=10, fill=CUP)
    p = ease((t-PICK[0])/(PICK[1]-PICK[0]))
    # 손: 컵 → 입 옆. 칫솔 머리는 입으로.
    d0 = (CUPX-40, CUPY+20); d1 = (DX+120, DHY+60)
    k0 = (CUPX+40, CUPY+20); k1 = (KX-100, KHY+50)
    dhx = d0[0]+(d1[0]-d0[0])*p; dhy = d0[1]+(d1[1]-d0[1])*p
    khx = k0[0]+(k1[0]-k0[0])*p; khy = k0[1]+(k1[1]-k0[1])*p
    # 받침 팔: 세면대 위에 손
    arm(d, DX-84, DHY+128, DX-110, TOP-26, 80, -1, DAD_SHIRT)
    arm(d, KX+52, KHY+118, KX+90, TOP-26, 66, 1, KID_SHIRT)
    if p <= 0:
        brush(d, CUPX-6, CUPY+20, CUPX-40, CUPY-90, BR1)
        brush(d, CUPX+6, CUPY+20, CUPX+40, CUPY-90, BR2)
        arm(d, DX+84, DHY+128, DX+110, TOP-26, 100, 1, DAD_SHIRT)
        arm(d, KX-52, KHY+118, KX-90, TOP-26, 80, -1, KID_SHIRT)
    else:
        # 들어 올리는 동안 칫솔 머리는 위로 → 입 쪽으로 눕는다
        dh = (dhx+(DX+28-dhx)*p - 40*(1-p), dhy-(1-p)*100 - 10*p)
        kh = (khx+(KX-18-khx)*p + 40*(1-p), khy-(1-p)*100 - 10*p)
        brush(d, dhx+wig, dhy, dh[0]+wig, dh[1], BR1)
        brush(d, khx-wig, khy, kh[0]-wig, kh[1], BR2)
        forearm(d, DX+100, DHY+220, dhx+wig, dhy, DAD_SHIRT)
        forearm(d, KX-74, KHY+170, khx-wig, khy, KID_SHIRT)
    for on, dur in ((T_SLOW, 2.4), (T_NORM, 1.6), (T_AGAIN, 1.6)):
        speak_mark(d, DX-140, DHY-10, t, on+0.1, on+dur)
    a_en = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 190, a_en, min(1, max(0, (t-3.6)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('brush_your_teeth', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 4.6, 9.4, 11.0))
