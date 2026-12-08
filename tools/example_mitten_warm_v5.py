"""장갑 안에 난로 들었어?(12/9): 상황(겨울 하원길, 털장갑 낀 아이가 두 손을 모음, 손에서 따끈)
→ 답(접시 두 개: 맨 얼음은 따뜻한 공기 알갱이를 맞고 줄줄 녹고, 장갑 씌운 얼음은 알갱이가 장갑에 막혀 그대로. 장갑을 들어 보면 얼음이 그대로).
사용: python3 example_mitten_warm_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, FBW, LT, LM, LG

WARM = (248, 186, 150); COAT = (236, 170, 160); COAT_D = (214, 146, 140)
MIT = (150, 176, 220); MIT_D = (124, 150, 200); MIT_CUFF = (246, 246, 250)
SKY_T = (206, 218, 240); SKY_B = (240, 238, 246); WALK = (224, 220, 230); WALK_L = (234, 230, 238)
ICE = (214, 236, 248); ICE_E = (170, 204, 232); ICE_H = (250, 252, 255)
PLATE = (255, 255, 255); PLATE_E = (220, 216, 230); WATER = (196, 222, 244)


def composite(im, layer):
    return Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')


def blob(ld, x, y, r, col, a):
    ld.ellipse([x-r, y-r, x+r, y+r], fill=col+(int(255*max(0, min(1, a))),))


def mitten(d, cx, cy, s=1.0, flip=False):
    """엄지가 달린 둥근 벙어리장갑(손목 흰 털 포함). cy는 몸통 가운데."""
    w, h = 86*s, 110*s
    d.rounded_rectangle([cx-w/2, cy-h/2, cx+w/2, cy+h/2], radius=int(42*s), fill=MIT)
    tx = cx+(-1 if flip else 1)*w/2
    d.ellipse([tx-26*s, cy-6*s, tx+26*s, cy+40*s], fill=MIT)
    d.rounded_rectangle([cx-w/2-6*s, cy+h/2-22*s, cx+w/2+6*s, cy+h/2+14*s], radius=int(16*s), fill=MIT_CUFF)
    for k in range(3):
        yy = cy-h/2+30*s+k*22*s
        d.line([cx-w/2+18*s, yy, cx+w/2-18*s, yy], fill=MIT_D, width=max(2, int(4*s)))


# ---------------- 장면 1: 겨울 하원길 ----------------
S1 = int(3.5*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), SKY_B); d = ImageDraw.Draw(im)
    for y in range(0, 700):
        d.line([0, y, W, y], fill=mix(SKY_T, SKY_B, y/700))
    d.rounded_rectangle([90, 380, 420, 700], radius=24, fill=(246, 224, 200))
    d.polygon([(70, 390), (255, 270), (440, 390)], fill=(232, 176, 150))
    for x in (140, 300):
        d.rounded_rectangle([x, 450, x+70, 520], radius=12, fill=(214, 232, 244))
    d.rectangle([880, 420, 900, 700], fill=(186, 160, 140))
    for a, l in ((-0.7, 110), (0.6, 120), (-0.3, 90), (0.9, 80)):
        d.line([890, 520, 890+math.sin(a)*l, 520-math.cos(a)*l], fill=(186, 160, 140), width=10)
    d.rectangle([0, 700, W, H], fill=WALK)
    for x in range(0, W, 180): d.line([x, 700, x-80, H], fill=WALK_L, width=6)
    d.text((W/2, 80), '장갑 안에 난로 있어?', font=FBW, fill=TXT, anchor='mm')
    cx = 560
    d.rounded_rectangle([cx-170, 640, cx+170, 1000], radius=110, fill=COAT)
    d.line([cx, 660, cx, 1000], fill=COAT_D, width=8)
    face(d, cx, 500, 130, 0, mood='wow' if t > 1.0 else 'smile')
    d.chord([cx-140, 350, cx+140, 560], 180, 360, fill=(160, 190, 170))
    d.ellipse([cx-30, 330, cx+30, 390], fill=(246, 246, 250))
    d.rectangle([cx-142, 445, cx+142, 470], fill=(140, 176, 150))
    # 팔(짧게) + 장갑 두 개를 가슴 앞에서 모음, 살짝 비비기
    rub = 10*math.sin(t*7) if 0.5 < t < 2.6 else 0
    for sx in (-1, 1):
        hx, hy = cx+sx*62+(rub if sx < 0 else -rub), 770
        d.line([cx+sx*150, 720, hx+sx*20, hy], fill=COAT_D, width=66)
        d.ellipse([cx+sx*150-33, 720-33, cx+sx*150+33, 720+33], fill=COAT_D)
        mitten(d, hx, hy, 0.9, flip=(sx > 0))
    # 장갑에서 따끈한 김이 살짝
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    for k in range(10):
        te = 0.8+k*0.22; u = t-te
        if u < 0 or u > 1.6: continue
        x = cx+((k*37) % 7-3)*26; y = 712-36*u
        blob(ld, x, y, 10+5*u, WARM, 0.55*(1-u/1.6))
    im = composite(im, layer)
    lab(im, '손: 따끈', (cx+300, 640), LT, t, 1.4)
    return im


# ---------------- 장면 2: 맨 얼음 vs 장갑 씌운 얼음 ----------------
S2 = int(14.5*F)
L_X, R_X, PY = 290, 790, 700       # 접시 중심
T_COVER = (0.6, 2.2); T_LIFT = (10.2, 11.6); MELT = (2.6, 10.0)


def plate(d, cx, cy):
    d.ellipse([cx-190, cy-34, cx+190, cy+54], fill=PLATE_E)
    d.ellipse([cx-180, cy-40, cx+180, cy+40], fill=PLATE)


def ice(d, cx, base, k):
    """k: 크기 비율(1 → 0)."""
    if k <= 0.02: return
    s = 150*k; h = 130*k
    d.rounded_rectangle([cx-s/2, base-h, cx+s/2, base], radius=int(26*k+4), fill=ICE, outline=ICE_E, width=5)
    d.line([cx-s/2+20*k, base-h+22*k, cx-s/2+20*k+40*k, base-h+22*k], fill=ICE_H, width=max(3, int(10*k)))


def puddle(d, cx, cy, k):
    if k <= 0: return
    rx = 40+120*k; ry = 10+22*k
    d.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=WATER)


# 따뜻한 공기 알갱이: 양옆·위에서 접시 쪽으로 천천히 다가옴
DOTS = []
for j in range(36):
    side = j % 2                      # 0: 왼쪽 접시로, 1: 오른쪽 접시로
    ang = math.pi*(0.15+0.7*((j*0.37) % 1.0))   # 위쪽 반원
    DOTS.append((side, ang, 2.4+(j//2)*0.42))


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, PY+20, W-40, PY+240], radius=30, fill=(230, 222, 214))   # 식탁
    base = PY+6
    melt = ease((t-MELT[0])/(MELT[1]-MELT[0]))
    for cx in (L_X, R_X): plate(d, cx, PY)
    puddle(d, L_X, PY+4, melt)
    ice(d, L_X, base, 1-0.88*melt)
    ice(d, R_X, base, 1-0.08*melt)
    # 장갑: 위에서 내려와 덮고, 나중에 들림
    down = ease((t-T_COVER[0])/(T_COVER[1]-T_COVER[0]))
    up = ease((t-T_LIFT[0])/(T_LIFT[1]-T_LIFT[0]))
    my = -200+(base-95+200)*down - 800*up
    if my > -260:
        mitten(d, R_X, my, 1.9)
    # 따뜻한 공기 알갱이
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    for side, ang, t0 in DOTS:
        u = t-t0
        if u < 0 or t > T_LIFT[0]+0.3: continue
        cx = L_X if side == 0 else R_X
        r0, r1 = 300, (70 if side == 0 else 150)
        k = min(1, u/2.2)
        r = r0+(r1-r0)*ease(k)
        x = cx+math.cos(ang)*r*(-1 if side == 0 else 1)*0.95
        y = base-60-math.sin(ang)*r
        if k >= 1:            # 도착 뒤: 맨 얼음은 스며들며 사라짐, 장갑은 튕겨 머묾
            v = u-2.2
            a = 0.7*(1-v/0.6) if side == 0 else 0.7*max(0, 1-v/1.4)
            if side == 1:
                x += math.cos(ang)*18*min(1, v/0.4)*0.95; y -= math.sin(ang)*18*min(1, v/0.4)
        else:
            a = 0.7*min(1, u/0.4)
        blob(ld, x, y, 16, WARM, a)
    im = composite(im, layer)
    ImageDraw.Draw(im).text((W/2, 80), '장갑 씌운 얼음은?', font=FBW, fill=TXT, anchor='mm')
    lab(im, '맨 얼음: 줄줄', (L_X, 900), LT, t, 4.6)
    lab(im, '장갑: 막아 줘', (R_X, 300), LM, t, 6.4, T_LIFT[0])
    lab(im, '얼음: 그대로', (R_X, 900), LG, t, 11.8)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/mitten_warm_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('mitten', s1, S1, s2, S2, out,
              preview=[(s1, int(2.0*F), S1), (s2, int(3.5*F), S2), (s2, int(8.0*F), S2), (s2, int(13.5*F), S2)])
