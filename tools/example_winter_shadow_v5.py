"""내 그림자가 아빠보다 커!(12/12): 상황(하원길 오후 세 시, 낮은 해, 아이 그림자가 길게 누워 아빠 발밑을 지나감)
→ 답(같은 아이, 해님만 움직임: 여름 해님은 높이 → 그림자 쪼그맣게 / 해님이 낮게 내려오면 → 그림자 길쭉하게).
그림자 길이 = 키 / tan(해 높이). 장면 2는 여름 76도 → 겨울 29도(서울 한낮, 천문연 역서).
사용: python3 example_winter_shadow_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import lab, stander, FBW, LT, LM, LG, KID_SHIRT, DAD_SHIRT

SKY_T, SKY_B = (186, 210, 238), (232, 238, 248)
WSKY_T, WSKY_B = (200, 204, 232), (244, 232, 226)
SUN = (250, 214, 130); SUN_GLOW = (252, 236, 186)
GROUND = (214, 224, 200); GROUND_D = (198, 210, 186)
SHADOW = (138, 144, 168)
BLD = [(214, 208, 228), (204, 214, 230), (222, 212, 222)]


def sky(d, top, bot, gy):
    for yy in range(0, gy):
        d.line([(0, yy), (W, yy)], fill=mix(top, bot, yy/gy))


def sun(d, cx, cy, r):
    d.ellipse([cx-r*1.55, cy-r*1.55, cx+r*1.55, cy+r*1.55], fill=SUN_GLOW)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SUN)


def ground(d, gy):
    d.rectangle([0, gy, W, H], fill=GROUND)
    for x in range(-40, W, 150): d.line([x, gy+70, x+60, gy+70], fill=GROUND_D, width=6)


def lying_shadow(d, fx, gy, L, s):
    """발(fx, gy)에서 오른쪽으로 길이 L만큼 바닥에 누운 그림자: 다리→몸→머리 순, 납작하게."""
    if L < 6: return
    th = 22*s                                     # 바닥에 누운 두께(원근으로 납작)
    d.ellipse([fx-30*s, gy-8*s, fx+30*s, gy+th+6*s], fill=SHADOW)   # 발밑
    body_end = fx+L*0.80
    d.rounded_rectangle([fx, gy-2, body_end, gy+th*1.6], radius=int(th), fill=SHADOW)
    d.rounded_rectangle([fx+L*0.42, gy-6, fx+L*0.80, gy+th*2.0], radius=int(th*1.2), fill=SHADOW)  # 어깨 쪽 넓게
    hr = max(8, L*0.10)
    d.ellipse([fx+L-hr*2, gy-th*0.4, fx+L, gy+th*2.2], fill=SHADOW)  # 머리


def person_height(s, r):
    return 300*s+2*r-8*s


# ---------------- 장면 1: 하원길 오후 세 시 ----------------
S1 = int(3.6*F)
GY1 = 880
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky(d, WSKY_T, WSKY_B, GY1)
    for j, (a, b, top) in enumerate([(560, 760, 420), (770, 940, 520), (950, 1080, 460)]):
        d.rounded_rectangle([a, top, b, GY1-90], radius=14, fill=BLD[j])
        for wy in range(top+30, GY1-130, 56):
            for wx in range(a+18, b-30, 40):
                d.rounded_rectangle([wx, wy, wx+18, wy+26], radius=4, fill=mix(BLD[j], (240, 244, 252), 0.45))
    sun(d, 110, 600, 50)
    ground(d, GY1-100)
    # 그림자 먼저(사람 아래로 깔리게). 해 높이 약 19도 → 키의 약 2.8배(그림 비율 그대로)
    ks, kr = 0.50, 46
    kh = person_height(ks, kr); kx = 200
    grow = ease(t/1.6)
    Lk = kh*2.8*(0.75+0.25*grow)
    dx, ds, dr = 700, 0.82, 64
    dh = person_height(ds, dr); dgy = GY1-50          # 아빠는 한 걸음 뒤(그림자 줄이 겹치지 않게)
    lying_shadow(d, dx, dgy, dh*2.8, 1.0)
    stander(d, dx, dgy, ds, 0, DAD_SHIRT, dr, mood='smile')
    lying_shadow(d, kx, GY1+30, Lk, 1.0)
    # 가방 멘 아이(가방은 몸 오른쪽 뒤로 살짝)
    d.rounded_rectangle([kx+18, GY1+30-kh+kr*2+10, kx+62, GY1+30-kh+kr*2+86], radius=14, fill=LM)
    stander(d, kx, GY1+30, ks, 0, KID_SHIRT, kr, mood='wow' if t > 1.2 else 'smile')
    d.text((W/2, 80), '내 그림자가 아빠보다 커!', font=FBW, fill=TXT, anchor='mm')
    return im


# ---------------- 장면 2: 해님 높이만 바꿔 보기 ----------------
S2 = int(13.4*F)
GY2 = 860
KX, KS, KR = 520, 0.55, 48
KH = person_height(KS, KR)
R_SUN = 440
A_SUM, A_WIN = 76.0, 29.0
T_MOVE = (4.6, 8.4)


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    k = ease((t-T_MOVE[0])/(T_MOVE[1]-T_MOVE[0]))
    alt = A_SUM+(A_WIN-A_SUM)*k
    sky(d, mix(SKY_T, WSKY_T, k), mix(SKY_B, WSKY_B, k), GY2)
    # 해님이 지나가는 길(옅은 점)
    for q in range(0, 25):
        a = math.radians(A_WIN+(A_SUM-A_WIN)*q/24)
        px, py = KX-R_SUN*math.cos(a), GY2-R_SUN*math.sin(a)
        d.ellipse([px-5, py-5, px+5, py+5], fill=mix(SKY_B, (255, 255, 255), 0.6))
    a = math.radians(alt)
    sx, sy = KX-R_SUN*math.cos(a), GY2-R_SUN*math.sin(a)
    sun(d, sx, sy, 52)
    ground(d, GY2)
    L = KH/math.tan(a)
    lying_shadow(d, KX, GY2, L, 1.0)
    stander(d, KX, GY2, KS, 0, KID_SHIRT, KR, mood='wow' if t > 8.6 else 'smile')
    d.text((W/2, 80), '해님이 낮으면?', font=FBW, fill=TXT, anchor='mm')
    s_a = math.radians(A_SUM); ssx, ssy = KX-R_SUN*math.cos(s_a), GY2-R_SUN*math.sin(s_a)
    w_a = math.radians(A_WIN); wsx, wsy = KX-R_SUN*math.cos(w_a), GY2-R_SUN*math.sin(w_a)
    lab(im, '여름 해님', (ssx+30, ssy-120), LT, t, 0.9, T_MOVE[0]-0.2)
    lab(im, '쪼그맣게', (KX+150, GY2+110), LG, t, 1.6, T_MOVE[0]-0.2)
    lab(im, '겨울 해님', (wsx+60, wsy-120), LM, t, T_MOVE[1]+0.3)
    lab(im, '길쭉하게', (KX+KH/math.tan(w_a)*0.55, GY2+110), LG, t, T_MOVE[1]+0.9)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/winter_shadow_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('wintershadow', s1, S1, s2, S2, out,
              preview=[(s1, int(3.0*F), S1), (s2, int(3.5*F), S2), (s2, int(6.5*F), S2), (s2, int(12.0*F), S2)])
