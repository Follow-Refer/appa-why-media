"""appa say: "Shh, the baby's sleeping."(거실, 둘째 낮잠 중). 한 장면 안에서만: 왼쪽 방에서 둘째가 자고,
거실에서 첫째가 쌓던 블록 탑이 와르르 무너진다 → 아빠가 손가락을 입에 대고 말한다 → 끝에 첫째도 손가락을 입에 댄다.
소리: 아빠 목소리로 천천히 → 보통 속도 → (첫째가 따라 할 때) 한 번 더. 아이 목소리는 합성하지 않는다. 마지막 3초 멈춤.
사용: python3 example_say_shh_baby_sleeping_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
import say
say.FEN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 70, index=1)   # 긴 문장이라 카드 글자를 조금 작게
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (236, 230, 242); FLOOR = (226, 214, 200); RUG = (214, 232, 244)
ROOM = (222, 216, 236); DOOR = (196, 186, 214); CRIB = (246, 214, 140); BLANKET = (214, 232, 244)
DAD_SHIRT = (160, 200, 170); KID_SHIRT = (246, 214, 140); PANTS = (150, 170, 210); INK = (90, 84, 100); EDGE = (222, 186, 160)
BLOCKS = [(232, 150, 120), (140, 160, 210), (160, 200, 170), (246, 214, 140)]

EN, KO = "Shh, the baby's sleeping.", '쉿, 아기 자고 있어.'
T_SLOW, T_NORM, T_AGAIN = 2.2, 5.2, 8.6
T_KID = 8.2                  # 첫째가 손가락을 입에 대는 순간
TOTAL = 15.0
GY = 1000                    # 바닥 선
KX, DX = 640, 900            # 첫째, 아빠


def backdrop(d):
    d.rectangle([0, 0, W, 800], fill=WALL)
    d.rectangle([0, 800, W, H], fill=FLOOR)
    # 왼쪽: 열린 방문 안쪽에 아기 침대
    d.rectangle([30, 400, 380, 800], fill=DOOR)
    d.rectangle([48, 418, 362, 800], fill=ROOM)
    d.ellipse([380, 940, 1060, 1060], fill=RUG)


def crib_and_baby(d, t):
    x0, x1, y0, y1 = 70, 340, 600, 760
    d.rounded_rectangle([x0, y0+60, x1, y1], radius=16, fill=(255, 250, 240))      # 매트
    bx, by = 150, y0+40
    r = 40                                                                         # 잠든 얼굴: 감은 눈, 작은 입
    d.ellipse([bx-r, by-r, bx+r, by+r], fill=SKIN)
    for sx in (bx-15, bx+15):
        d.arc([sx-8, by-4, sx+8, by+8], 200, 340, fill=INK, width=4)
    d.arc([bx-6, by+12, bx+6, by+20], 20, 160, fill=(220, 140, 130), width=3)
    d.rounded_rectangle([bx+20, by-20, x1-20, by+44], radius=28, fill=BLANKET)     # 이불
    for x in range(x0, x1+1, 30):                                                  # 침대 살
        d.line([x, y0-10, x, y1], fill=CRIB, width=8)
    d.line([x0-6, y0-10, x1+6, y0-10], fill=CRIB, width=14)
    d.line([x0-6, y1, x1+6, y1], fill=CRIB, width=14)
    for j in range(3):                                                             # 천천히 떠오르는 z
        u = ((t*0.35)+j/3) % 1
        a = math.sin(math.pi*u)
        c = tuple(int(255-(255-v)*a) for v in (140, 160, 210))
        f = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 30+10*j, index=1)
        d.text((200+j*34, 560-u*90-j*10), 'z', font=f, fill=c, anchor='mm')


def blocks(d, t):
    """0~0.6초 탑 → 0.6~1.6초 와르르 바닥으로."""
    tower = [(400, GY-34-i*68) for i in range(4)]
    rest = [(230, GY-34), (300, GY-34), (370, GY-30), (440, GY-34)]
    k = ease((t-0.6)/1.0)
    for i, ((x0, y0), (x1, y1)) in enumerate(zip(tower, rest)):
        x = x0+(x1-x0)*k; y = y0+(y1-y0)*k
        ang = (i*25-30)*k
        lay = Image.new('RGBA', (90, 90), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([11, 11, 79, 79], radius=10, fill=BLOCKS[i])
        yield lay.rotate(ang, resample=Image.BICUBIC), (int(x-45), int(y-45))


def kid(d, t):
    """바닥에 앉은 첫째. 다리는 앞으로, 팔은 짧게."""
    cx = KX
    d.rounded_rectangle([cx-110, GY-50, cx+10, GY-6], radius=22, fill=PANTS)      # 앞으로 뻗은 다리
    d.ellipse([cx-138, GY-50, cx-92, GY-6], fill=SKIN)
    d.rounded_rectangle([cx-56, GY-220, cx+56, GY-30], radius=44, fill=KID_SHIRT)
    hy = GY-290
    if t < T_KID:
        mood = 'wow' if 0.8 < t < 3.5 else 'smile'
        face(d, cx, hy, 70, 0, mood=mood)
        d.line([cx+40, GY-190, cx+70, GY-110], fill=KID_SHIRT, width=30)         # 오른팔 몸 옆
        d.ellipse([cx+52, GY-130, cx+88, GY-94], fill=SKIN)
    else:
        face(d, cx, hy, 70, 0, mood='flat')
        k = ease((t-T_KID)/0.5)
        hx, hyy = cx+70-60*k, GY-110-(GY-110-(hy+52))*k                          # 손이 입 앞으로
        d.line([cx+40, GY-190, hx, hyy], fill=KID_SHIRT, width=30)
        d.ellipse([hx-18, hyy-18, hx+18, hyy+18], fill=SKIN, outline=EDGE, width=3)
        if k > 0.9:
            d.rounded_rectangle([hx-5, hyy-36, hx+5, hyy-12], radius=5, fill=SKIN, outline=EDGE, width=3)  # 세운 검지
    d.line([cx-40, GY-190, cx-64, GY-110], fill=KID_SHIRT, width=30)              # 왼팔 몸 옆
    d.ellipse([cx-82, GY-130, cx-46, GY-94], fill=SKIN)


def dad(d, t):
    cx = DX
    for dx in (-36, 36):
        d.rounded_rectangle([cx+dx-28, 760, cx+dx+28, GY], radius=26, fill=PANTS)
        d.ellipse([cx+dx-32, GY-20, cx+dx+32, GY+12], fill=SKIN)
    d.rounded_rectangle([cx-100, 520, cx+100, 780], radius=70, fill=DAD_SHIRT)
    d.line([cx+90, 550, cx+116, 720], fill=DAD_SHIRT, width=40)                    # 오른팔 몸 옆
    d.ellipse([cx+93, 698, cx+139, 742], fill=SKIN)
    hy = 430
    face(d, cx, hy, 92, 0, mood='smile')
    k = ease((t-1.6)/0.6)                                                           # 왼손: 몸 옆 → 입 앞
    hx = cx-110+100*k; hyy = 720-(720-(hy+74))*k
    d.line([cx-88, 560, hx, hyy+30*k], fill=DAD_SHIRT, width=40)
    d.ellipse([hx-23, hyy-22, hx+23, hyy+22], fill=SKIN, outline=EDGE, width=3)
    if k > 0.9:
        d.rounded_rectangle([hx-7, hyy-50, hx+7, hyy-16], radius=7, fill=SKIN, outline=EDGE, width=3)     # 세운 검지
    for on, dur in ((T_SLOW, 2.6), (T_NORM, 2.2), (T_AGAIN, 2.2)):
        if on <= t <= on+dur:
            for j in range(3):
                r = 18+j*16+6*math.sin((t-on)*8-j)
                d.arc([cx+124-r, hy-r, cx+124+r, hy+r], -40, 40, fill=(232, 150, 120), width=6)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    backdrop(d)
    crib_and_baby(d, t)
    for lay, pos in blocks(d, t):
        im.paste(lay, pos, lay)
    d = ImageDraw.Draw(im)
    kid(d, t)
    dad(d, t)
    d.text((W/2, 64), '거실, 아기 낮잠 중', font=FTI, fill=TXT, anchor='mm')
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 190, a, min(1, max(0, (t-3.6)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('shh_baby', scene, TOTAL, clips, out, preview=pv, preview_times=(1.0, 4.5, 9.2, 13.5))
