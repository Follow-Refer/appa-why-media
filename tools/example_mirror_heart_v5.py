"""어제 그린 하트가 거울에 또 나왔어!(12/8): 상황(저녁 목욕, 김 서린 거울에 어제 그린 하트가 다시 보임)
→ 답(맑은 거울에 손가락이 하트를 그리면 반짝 흔적만 남고 사라짐 → '하~' 김이 차오르는데 흔적 자리만 김이 다르게 앉아 하트 짠).
사용: python3 example_mirror_heart_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import numpy as np
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, HAIR, FBW, LT, LM, LG, MOUTH

TILE = (226, 236, 240); TILE_L = (212, 226, 232)
MIR = (196, 216, 232); MIR_HI = (222, 234, 244); FRAME = (246, 246, 250)
FOG = (250, 250, 252); WARM = (248, 196, 170); SLEEVE = (246, 200, 150)


def heart_pts(cx, cy, s, n=400):
    pts = []
    for k in range(n+1):
        a = 2*math.pi*k/n
        x = 16*math.sin(a)**3
        y = 13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)
        pts.append((cx+x*s, cy-y*s))
    return pts


def mirror_base(d, box):
    x0, y0, x1, y1 = box
    d.rounded_rectangle([x0-18, y0-18, x1+18, y1+18], radius=40, fill=FRAME)
    d.rounded_rectangle(box, radius=28, fill=MIR)
    d.line([x0+60, y0+140, x0+150, y0+50], fill=MIR_HI, width=18)
    d.line([x0+60, y0+220, x0+230, y0+50], fill=MIR_HI, width=10)


def bathroom(d):
    d.rectangle([0, 0, W, H], fill=TILE)
    for x in range(0, W, 120): d.line([x, 0, x, H], fill=TILE_L, width=3)
    for y in range(0, H, 120): d.line([0, y, W, y], fill=TILE_L, width=3)


# 김 질감: 작은 점(물방울)들을 미리 만들어 둠
rng = np.random.default_rng(7)
DROPS = rng.uniform(0, 1, (5200, 3))


def fog_layer(box, cover, heart_mask, heart_k):
    """cover(x)->0~1 김 덮임, heart_mask: L 이미지(하트 선 255), heart_k: 하트 자리에서 김이 덜 앉는 정도."""
    x0, y0, x1, y1 = box
    base = Image.new('L', (W, H), 0); bd = ImageDraw.Draw(base)
    xs = np.linspace(x0, x1, 60)
    for j in range(len(xs)-1):
        a = cover((xs[j]+xs[j+1])/2)
        if a > 0: bd.rectangle([xs[j], y0, xs[j+1]+1, y1], fill=int(190*a))
    dots = Image.new('L', (W, H), 0); dd = ImageDraw.Draw(dots)
    for u, v, r in DROPS:
        x = x0+u*(x1-x0); y = y0+v*(y1-y0); a = cover(x)
        if a <= 0: continue
        rr = 2+r*4
        dd.ellipse([x-rr, y-rr, x+rr, y+rr], fill=int(60*a))
    alpha = np.minimum(255, np.asarray(base, dtype=np.float32)+np.asarray(dots, dtype=np.float32))
    if heart_k > 0:
        m = np.asarray(heart_mask, dtype=np.float32)/255.0
        alpha = alpha*(1-0.8*heart_k*m)
    clip = Image.new('L', (W, H), 0); ImageDraw.Draw(clip).rounded_rectangle(box, radius=28, fill=255)
    alpha = alpha*np.asarray(clip, dtype=np.float32)/255.0
    layer = Image.new('RGBA', (W, H), FOG+(0,))
    layer.putalpha(Image.fromarray(alpha.astype(np.uint8)))
    return layer


def make_mask(pts, width):
    m = Image.new('L', (W, H), 0); md = ImageDraw.Draw(m)
    md.line(pts, fill=255, width=width, joint='curve')
    for p in (pts[0], pts[-1]):
        md.ellipse([p[0]-width/2, p[1]-width/2, p[0]+width/2, p[1]+width/2], fill=255)
    return m


# ---------------- 장면 1: 김 서린 욕실 거울 ----------------
S1 = int(3.5*F)
BOX1 = (150, 170, 820, 760)
HP1 = heart_pts(470, 460, 11)
MASK1 = make_mask(HP1, 34)


def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), TILE); d = ImageDraw.Draw(im)
    bathroom(d)
    mirror_base(d, BOX1)
    hk = min(1, max(0, (t-0.4)/1.4))
    im = Image.alpha_composite(im.convert('RGBA'), fog_layer(BOX1, lambda x: 1.0, MASK1, hk)).convert('RGB')
    d = ImageDraw.Draw(im)
    # 세면대
    d.rounded_rectangle([110, 800, 720, 880], radius=30, fill=FRAME)
    d.text((W/2, 80), '어제 그린 하트가 또!', font=FBW, fill=TXT, anchor='mm')
    # 아이(오른쪽 아래, 앞모습, 놀란 얼굴) — 목욕 후 수건
    cx = 880
    d.rounded_rectangle([cx-150, 900, cx+150, 1140], radius=100, fill=(214, 232, 244))
    face(d, cx, 790, 120, 0, mood='wow' if t > 1.6 else 'smile')
    return im


# ---------------- 장면 2: 답 ----------------
S2 = int(14.0*F)
BOX2 = (270, 170, 1000, 860)
HP2 = heart_pts(650, 500, 12)
MASK2 = make_mask(HP2, 40)
DRAW0, DRAW1 = 0.6, 3.6       # 손가락이 하트를 그리는 시간
FOG0, FOG1 = 6.0, 9.5         # 하~ 김이 차오르는 시간


def finger(d, x, y):
    """아래에서 올라온 손(검지만 폄). 소매는 화면 아래로 곧게."""
    if y+120 < H: d.rounded_rectangle([x-46, y+120, x+70, max(H+40, y+200)], radius=40, fill=SLEEVE)
    d.rounded_rectangle([x-40, y+40, x+64, y+150], radius=38, fill=SKIN)
    d.rounded_rectangle([x-14, y-6, x+14, y+70], radius=14, fill=SKIN)
    d.ellipse([x-8, y-2, x+8, y+12], fill=(244, 214, 194))


def side_kid(d, cx, cy, r, blowing):
    d.rounded_rectangle([cx-r*0.95, cy+r*0.75, cx+r*0.75, cy+r*2.2], radius=int(r*0.6), fill=(214, 232, 244))
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN)
    d.chord([cx-r-2, cy-r-6, cx+r+2, cy+r*0.2], 180, 360, fill=HAIR)
    d.pieslice([cx-r-2, cy-r*1.0, cx+r*0.2, cy+r*0.9], 90, 270, fill=HAIR)
    d.ellipse([cx+r*0.92-14, cy+r*0.02-14, cx+r*0.92+14, cy+r*0.02+20], fill=SKIN)
    d.ellipse([cx+r*0.48-9, cy-r*0.22-10, cx+r*0.48+9, cy-r*0.22+10], fill=INK)
    d.ellipse([cx+r*0.30-22, cy+r*0.28-12, cx+r*0.30+22, cy+r*0.28+12], fill=(250, 206, 196))
    mx, my = cx+r*0.86, cy+r*0.48
    if blowing:
        d.ellipse([mx-20, my-16, mx+14, my+22], fill=MOUTH)
    else:
        d.arc([mx-30, my-14, mx+6, my+10], 20, 160, fill=LIP, width=5)
    return mx+10, my


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), TILE); d = ImageDraw.Draw(im)
    bathroom(d)
    mirror_base(d, BOX2)
    d.text((W/2, 80), '하트는 숨어 있었어', font=FBW, fill=TXT, anchor='mm')
    # 손가락 흔적: 그리는 동안은 반짝, 손이 떠나면 아주 희미하게
    pd = min(1, max(0, (t-DRAW0)/(DRAW1-DRAW0)))
    k_end = int(len(HP2)*pd)
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    glow = 1.0 if t < DRAW1+0.6 else max(0.22, 1-(t-DRAW1-0.6)/1.4)
    if t >= FOG1: glow = max(0, 0.22*(1-(t-FOG1)/1.0))
    for j in range(0, k_end, 8):
        x, y = HP2[j]
        ld.ellipse([x-6, y-6, x+6, y+6], fill=(255, 236, 170, int(230*glow)))
    im = Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')
    # 김 차오름(왼쪽→오른쪽)
    if t > FOG0:
        front = BOX2[0]-80+(BOX2[2]-BOX2[0]+200)*ease((t-FOG0)/(FOG1-FOG0))
        cover = lambda x: max(0, min(1, (front-x)/120))
        hk = min(1, max(0, (t-FOG0-0.5)/1.5))
        im = Image.alpha_composite(im.convert('RGBA'), fog_layer(BOX2, cover, MASK2, hk)).convert('RGB')
    d = ImageDraw.Draw(im)
    # 손가락: 그리는 동안 하트 위, 끝나면 아래로 빠짐
    if t < DRAW1+1.6:
        if t < DRAW0:
            fx, fy = HP2[0][0], HP2[0][1]+300*(1-ease(t/DRAW0))
        elif t <= DRAW1:
            fx, fy = HP2[min(k_end, len(HP2)-1)]
        else:
            fx, fy = HP2[-1]; fy += 700*ease((t-DRAW1)/1.6)
        finger(d, fx, fy)
    # 아이: 김 불 때 왼쪽에서 들어옴
    kin = ease((t-4.6)/1.0)
    if kin > 0:
        kx = -120+250*kin
        mx, my = side_kid(d, kx, 560, 100, FOG0-0.3 < t < FOG1)
        if FOG0-0.3 < t < FOG1+0.3:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); l2 = ImageDraw.Draw(lay)
            for k in range(40):
                u = t-(FOG0-0.3+k*0.09)
                if u < 0 or u > 1.2: continue
                x = mx+40+200*u; y = my-10*u+((k*37) % 9-4)*26*u
                r = 16+34*u
                l2.ellipse([x-r, y-r, x+r, y+r], fill=WARM+(int(70*(1-u/1.2)),))
            im = Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB')
    lab(im, '손가락 흔적', (650, 930), LT, t, 2.0, 5.6)
    lab(im, '하~', (190, 380), LM, t, 6.0, 9.8)
    lab(im, '김이 다르게', (650, 930), LM, t, 8.2, 10.6)
    lab(im, '하트 짠!', (650, 930), LG, t, 10.8)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/mirror_heart_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('mirror_heart', s1, S1, s2, S2, out,
              preview=[(s1, int(2.6*F), S1), (s2, int(2.5*F), S2), (s2, int(7.0*F), S2), (s2, int(9.2*F), S2)])
