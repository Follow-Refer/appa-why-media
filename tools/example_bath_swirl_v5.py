"""물이 빙글빙글 돌면서 구멍으로 들어가!(12/7): 상황(저녁 목욕 뒤 욕조, 수건 쓴 아이가 배수구 회오리를 들여다봄)
→ 답(위에서 본 세면대 둘: 왼쪽은 손으로 이쪽으로, 오른쪽은 저쪽으로 휘휘 → 마개 빼면 각각 저은 쪽으로 빙글, 구멍 가까이 갈수록 빨라짐).
사용: python3 example_bath_swirl_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, HAIR, FBW, LT, LM, LG, MOUTH

TILE = (232, 236, 244); TILE_L = (220, 226, 238)
TUB = (252, 252, 255); TUB_E = (222, 226, 238)
WATER = (196, 222, 242); WATER_D = (178, 208, 234)
TOWEL = (246, 200, 170); TOWEL_D = (232, 178, 150)
SLEEVE = (246, 200, 150); DRAIN = (150, 160, 182)
DUCK = (246, 214, 120); BEAK = (236, 160, 110)


def composite(im, layer):
    return Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')


def tiles(d):
    for x in range(0, W, 120): d.line([x, 0, x, H], fill=TILE_L, width=3)
    for y in range(0, H, 120): d.line([0, y, W, y], fill=TILE_L, width=3)


def swirl_arcs(ld, cx, cy, R, ang, sgn, col, a, n=4):
    """물 위에 도는 흰 줄무늬(나선 조각). ang: 회전각, sgn: +1 화면 시계 / -1 반시계."""
    for k in range(n):
        base = ang + k*2*math.pi/n
        pts = []
        for j in range(14):
            u = j/13
            r = R*(0.92-0.75*u)
            th = base + sgn*u*2.2
            pts.append((cx+r*math.cos(th), cy+r*math.sin(th)))
        ld.line(pts, fill=col+(int(255*a),), width=9, joint='curve')


def duck(d, x, y, s=1.0, facing=1):
    d.ellipse([x-30*s, y-20*s, x+30*s, y+22*s], fill=DUCK)
    hx = x+facing*20*s
    d.ellipse([hx-17*s, y-38*s, hx+17*s, y-6*s], fill=DUCK)
    d.polygon([(hx+facing*14*s, y-24*s), (hx+facing*30*s, y-20*s), (hx+facing*14*s, y-14*s)], fill=BEAK)
    d.ellipse([hx+facing*3*s-4*s, y-30*s, hx+facing*3*s+4*s, y-22*s], fill=INK)


# ---------------- 장면 1: 목욕 끝, 욕조 위에서 ----------------
S1 = int(4.2*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), TILE); d = ImageDraw.Draw(im); tiles(d)
    d.text((W/2, 80), '물이 빙글빙글!', font=FBW, fill=TXT, anchor='mm')
    # 욕조(위에서)
    d.rounded_rectangle([90, 170, 990, 760], radius=150, fill=TUB, outline=TUB_E, width=10)
    d.rounded_rectangle([140, 220, 940, 710], radius=120, fill=WATER)
    dx, dy = 780, 465
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    ang = t*2.4
    for k in range(3):
        ld.ellipse([dx-150+k*40, dy-150+k*40, dx+150-k*40, dy+150-k*40], outline=WATER_D+(255,), width=6)
    swirl_arcs(ld, dx, dy, 150, -ang, -1, (255, 255, 255), 0.85)
    im = composite(im, layer); d = ImageDraw.Draw(im)
    d.ellipse([dx-22, dy-22, dx+22, dy+22], fill=DRAIN)
    # 오리 하나가 회오리를 따라 천천히 돎
    r = 120-12*math.sin(t*0.8); th = -t*1.3+1.0
    duck(d, dx+r*math.cos(th), dy+r*math.sin(th), 0.9, -1 if math.sin(th) > 0 else 1)
    # 수건 쓴 아이(욕조 아래쪽 가장자리에서 들여다봄)
    cx, cy = 430, 880
    d.rounded_rectangle([cx-210, cy+40, cx+210, H+60], radius=120, fill=TOWEL)
    d.ellipse([cx-170, cy-170, cx+170, cy+170], fill=TOWEL)
    face(d, cx, cy+10, 120, 0, mood='wow')
    d.chord([cx-176, cy-176, cx+176, cy+40], 180, 360, fill=TOWEL)
    d.arc([cx-176, cy-176, cx+176, cy+60], 190, 350, fill=TOWEL_D, width=8)
    return im


# ---------------- 장면 2: 세면대 둘, 위에서 ----------------
S2 = int(13.6*F)
CEN = [(285, 700, 1), (795, 700, -1)]   # (x, y, 방향 +1 화면 시계 / -1 반시계)
RB = 205; RH = 70
COLS = [LT, LM]
STIR0, STIR1, OUT1, OPEN = 0.8, 5.0, 5.8, 6.2

BUB = []
for j in range(9):
    BUB.append((j*0.37 % 1.0, j*2*math.pi/9 + (j % 3)*0.4))


def hand_top(d, x, y, sgn):
    """위에서 본 손(손등). 소매는 화면 아래로 이어짐(몸 쪽)."""
    if y+30 < H+20: d.rounded_rectangle([x-46, y+30, x+46, H+60], radius=40, fill=SLEEVE)
    d.ellipse([x-38, y-30, x+38, y+56], fill=SKIN)
    for k in range(4):
        fx = x-27+k*18
        d.rounded_rectangle([fx-9, y-62+abs(k-1.5)*6, fx+9, y-10], radius=9, fill=SKIN)
    d.rounded_rectangle([x+30, y-8, x+52, y+30], radius=11, fill=SKIN) if sgn > 0 else \
        d.rounded_rectangle([x-52, y-8, x-30, y+30], radius=11, fill=SKIN)


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), TILE); d = ImageDraw.Draw(im); tiles(d)
    d.text((W/2, 80), '저으면 어느 쪽으로 돌까?', font=FBW, fill=TXT, anchor='mm')
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    hands = []
    for b, (cx, cy, sgn) in enumerate(CEN):
        d.ellipse([cx-RB-26, cy-RB-26, cx+RB+26, cy+RB+26], fill=TUB, outline=TUB_E, width=8)
        d.ellipse([cx-RB, cy-RB, cx+RB, cy+RB], fill=WATER)
        # 손 위치
        if t < STIR0:
            hp = None
        elif t < STIR1:
            th = -math.pi/2 + sgn*(t-STIR0)*2*math.pi/2.0
            hp = (cx+RH*math.cos(th), cy+RH*math.sin(th))
        elif t < OUT1:
            th = -math.pi/2 + sgn*(STIR1-STIR0)*2*math.pi/2.0
            u = ease((t-STIR1)/(OUT1-STIR1))
            hp = (cx+RH*math.cos(th), cy+RH*math.sin(th)+u*520)
        else:
            hp = None
        # 물의 회전: 젓기 동안 서서히, 마개 뺀 뒤 강하게
        if t < STIR0: w = 0
        elif t < OPEN: w = 0.5*min(1, (t-STIR0)/2.0)
        else: w = 0.5+1.5*ease((t-OPEN)/2.5)
        ang = sgn*(0.25*(t-STIR0)**2 if t < STIR0+2 else 1.0+0.5*(t-STIR0-2))
        if t > OPEN: ang += sgn*1.6*(t-OPEN)**1.5
        a = min(1, max(0, (t-STIR0-0.6)/1.2))
        if a > 0:
            swirl_arcs(ld, cx, cy, RB*0.95, ang, sgn, COLS[b], 0.55*a)
        # 마개 뺀 뒤: 거품 방울이 나선으로 빨려 들어감(가까울수록 빨라짐)
        if t > OPEN:
            for (ph, th0) in BUB:
                u = ((t-OPEN)/3.2+ph) % 1.0
                r = RB*0.85*(1-u)**0.9 + 14
                th = th0 + sgn*(1.2*(t-OPEN) + 9*u**2)
                bx, by = cx+r*math.cos(th), cy+r*math.sin(th)
                rr = 10+6*(1-u)
                al = min(1, (t-OPEN)/0.6)*(1 if u < 0.85 else (1-u)/0.15)
                ld.ellipse([bx-rr, by-rr, bx+rr, by+rr], fill=(255, 255, 255, int(235*al)))
        hands.append((hp, sgn))
    im = composite(im, layer); d = ImageDraw.Draw(im)
    for b, (cx, cy, sgn) in enumerate(CEN):
        if t < OPEN:
            d.ellipse([cx-24, cy-24, cx+24, cy+24], fill=(214, 218, 230), outline=(190, 196, 214), width=4)   # 마개
            d.ellipse([cx-6, cy-6, cx+6, cy+6], fill=(190, 196, 214))
        else:
            k = ease((t-OPEN)/0.6)
            d.ellipse([cx-24, cy-24, cx+24, cy+24], fill=mix((214, 218, 230), DRAIN, k))
    for hp, sgn in hands:
        if hp: hand_top(d, hp[0], hp[1], sgn)
    lab(im, '휘휘', (CEN[0][0], 400), LT, t, 1.4, 5.6)
    lab(im, '휘휘', (CEN[1][0], 400), LM, t, 1.4, 5.6)
    lab(im, '마개 쏙', (W/2, 250), LG, t, 6.0, 7.8)
    lab(im, '저은 쪽 빙글', (W/2, 250), LG, t, 8.3)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/bath_swirl_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('swirl', s1, S1, s2, S2, out,
              preview=[(s1, int(2.0*F), S1), (s2, int(3.0*F), S2), (s2, int(7.0*F), S2), (s2, int(12.5*F), S2)])
