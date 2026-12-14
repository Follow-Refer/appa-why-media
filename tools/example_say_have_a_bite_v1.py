"""appa say: "Can I have a bite?"(식탁, 간식 시간). 한 장면 안에서만: 식탁에 첫째가 사과를 들고 앉아 있고,
옆에 앉은 아빠가 한 입 달라고 한다. 세 번째에 첫째가 사과를 내밀고, 아빠가 받아 한 입 베어 문다.
소리: 아빠 목소리로 천천히 → 보통 속도 → (첫째가 건네기 시작할 때) 한 번 더. 아이 목소리는 합성하지 않는다.
팔은 두 마디(어깨-팔꿈치-손) 같은 길이로 계산해서 늘어나지 않게 한다. 마지막 3초 멈춤.
사용: python3 example_say_have_a_bite_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
import say
say.FEN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 80, index=1)
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 236, 228); FLOOR = (222, 210, 196)
TABLE = (226, 206, 180); TABLE_D = (206, 184, 158)
DAD_SHIRT = (160, 190, 170); KID_SHIRT = (246, 200, 150); EDGE = (222, 186, 160)
APPLE = (236, 140, 130); APPLE_IN = (250, 240, 214); STEM = (150, 120, 100); LEAF = (160, 200, 170); PLATE = (214, 232, 244)

EN, KO = 'Can I have a bite?', '한 입만 줄래?'
T_SLOW, T_NORM, T_AGAIN = 2.2, 5.4, 8.4
GIVE = (8.4, 10.2)      # 첫째 손이 아빠 쪽으로
EAT = (10.6, 11.8)      # 아빠 손이 입으로
TOTAL = 15.0
TOP = 770               # 식탁 윗면
DX, DHY = 330, 520      # 아빠 머리
KX, KHY = 750, 560      # 첫째 머리


def apple(d, x, y, bitten=False, s=1.0):
    """사과(빨강 대신 부드러운 주황빨강). bitten이면 오른쪽에 한 입 자국."""
    d.ellipse([x-34*s, y-30*s, x+34*s, y+34*s], fill=APPLE)
    d.line([x, y-30*s, x+4*s, y-46*s], fill=STEM, width=5)
    d.ellipse([x+4*s, y-48*s, x+22*s, y-38*s], fill=LEAF)
    if bitten:
        d.ellipse([x+18*s, y-12*s, x+48*s, y+18*s], fill=APPLE_IN)


def ik_down(sx, sy, hx, hy, L):
    """두 마디 길이 L로 어깨→손. 팔꿈치는 늘 아래쪽(자연스럽게 늘어진 팔)."""
    dx, dy = hx-sx, hy-sy; D = math.hypot(dx, dy) or 1
    dist = min(D, 2*L-1)
    mx, my = sx+dx/D*dist/2, sy+dy/D*dist/2
    h = math.sqrt(max(0, L*L-(dist/2)**2))
    nx, ny = -dy/D, dx/D
    c1 = (mx+nx*h, my+ny*h); c2 = (mx-nx*h, my-ny*h)
    return c1 if c1[1] >= c2[1] else c2


def arm(d, sx, sy, hx, hy, L, side, col):
    ex, ey = ik_down(sx, sy, hx, hy, L)
    d.ellipse([sx-20, sy-20, sx+20, sy+20], fill=col)
    d.line([sx, sy, ex, ey], fill=col, width=38)
    d.ellipse([ex-19, ey-19, ex+19, ey+19], fill=col)
    d.line([ex, ey, hx, hy], fill=col, width=34)
    d.ellipse([hx-28, hy-28, hx+28, hy+28], fill=SKIN, outline=EDGE, width=3)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    d.rectangle([0, 900, W, H], fill=FLOOR)
    d.text((W/2, 64), '간식 시간, 식탁에서', font=FTI, fill=TXT, anchor='mm')
    # 몸통(식탁 뒤)
    d.rounded_rectangle([DX-110, DHY+80, DX+110, TOP+40], radius=70, fill=DAD_SHIRT)
    d.rounded_rectangle([KX-80, KHY+64, KX+80, TOP+40], radius=56, fill=KID_SHIRT)
    eating = EAT[1] <= t
    face(d, DX, DHY, 92, 0, mood='wow' if EAT[0]+0.6 <= t < EAT[1]+0.6 else 'smile')
    if eating:  # 오물오물 볼
        d.ellipse([DX+40, DHY+30, DX+84, DHY+70], fill=(250, 206, 196))
    face(d, KX, KHY, 72, 0, mood='smile')
    # 식탁
    d.rounded_rectangle([60, TOP, W-60, TOP+44], radius=18, fill=TABLE)
    d.rectangle([90, TOP+44, W-90, 900], fill=TABLE_D)
    # 첫째 앞 작은 접시(빈 접시)
    d.chord([KX-20, TOP-26, KX+140, TOP+20], 0, 180, fill=PLATE)
    # 첫째: 오른손은 식탁 위, 왼손으로 사과를 들고 아빠 쪽으로 내민다
    k = ease((t-GIVE[0])/(GIVE[1]-GIVE[0]))
    back = ease((t-(GIVE[1]+0.6))/1.0)          # 건넨 뒤 손 내림
    arm(d, KX+52, KHY+118, KX+80, TOP-26, 66, 1, KID_SHIRT)
    kh0 = (KX-70, TOP-36); kh1 = (575, TOP-150)
    kx_ = kh0[0]+(kh1[0]-kh0[0])*k; ky_ = kh0[1]+(kh1[1]-kh0[1])*k
    if back > 0:
        kx_ = kh1[0]+(kh0[0]-kh1[0])*back; ky_ = kh1[1]+(kh0[1]-kh1[1])*back
    arm(d, KX-52, KHY+118, kx_, ky_, 80, -1, KID_SHIRT)
    # 아빠: 왼손은 식탁 위, 오른손이 받아서 입으로
    arm(d, DX-84, DHY+128, DX-90, TOP-26, 80, -1, DAD_SHIRT)
    dh0 = (DX+90, TOP-30); dh1 = (495, TOP-140); dh2 = (DX+60, DHY+90)
    a = ease((t-(GIVE[0]+0.4))/(GIVE[1]-GIVE[0]))
    e = ease((t-EAT[0])/(EAT[1]-EAT[0])) - 0.85*ease((t-(EAT[1]+0.2))/0.8)   # 입까지 갔다가 조금 내림
    hx = dh0[0]+(dh1[0]-dh0[0])*a; hy = dh0[1]+(dh1[1]-dh0[1])*a
    hx = hx+(dh2[0]-hx)*e; hy = hy+(dh2[1]-hy)*e
    arm(d, DX+84, DHY+128, hx, hy, 100, 1, DAD_SHIRT)
    # 사과: 첫째 손 → 아빠 손 → 입 → 한 입 자국
    if t < GIVE[1]:
        apple(d, kx_, ky_-40)
    else:
        apple(d, hx, hy-40, bitten=t >= EAT[1])
    for on, dur in ((T_SLOW, 2.0), (T_NORM, 1.4), (T_AGAIN, 1.4)):
        speak_mark(d, DX-140, DHY-10, t, on+0.1, on+dur)
    a_en = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 190, a_en, min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('have_a_bite', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 4.0, 9.6, 13.5))
