"""눈 감고 똑바로 갔는데 미끄럼틀에 와 있어!(12/27): 상황(놀이터, 아이가 눈 감고 아빠한테 걸어감)
→ 답(위에서 본 놀이터: 눈 뜨고 걸으면 발자국이 아빠까지 쭉, 눈 감으면 조금씩 휘어서 미끄럼틀로).
사용: python3 example_blind_walk_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import lab, LT, LM, LG, HAIR, DAD_SHIRT, KID_SHIRT, PANTS

SAND = (238, 222, 190); SAND_D = (222, 204, 168); GRASS = (190, 218, 184); FOOT = (196, 172, 132)
SLIDE = (232, 170, 150); SLIDE_D = (210, 146, 128); LADDER = (150, 170, 210)


def face2(d, cx, cy, r, closed=False, mood='smile'):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN)
    d.chord([cx-r-2, cy-r-6, cx+r+2, cy+r*0.38], 180, 360, fill=HAIR)
    ex = r*0.38; ey = cy+r*0.08; er = r*0.11
    for sx in (cx-ex, cx+ex):
        if closed:
            d.arc([sx-er*1.6, ey-er*1.4, sx+er*1.6, ey+er*1.0], 20, 160, fill=INK, width=max(3, int(r*0.08)))
        else:
            d.ellipse([sx-er, ey-er*1.1, sx+er, ey+er*1.1], fill=INK)
    my = cy+r*0.50
    if mood == 'wow':
        d.ellipse([cx-r*0.15, my-r*0.06, cx+r*0.15, my+r*0.22], fill=(200, 110, 118))
    else:
        d.arc([cx-r*0.26, my-r*0.16, cx+r*0.26, my+r*0.16], 20, 160, fill=LIP, width=max(3, int(r*0.07)))
    d.ellipse([cx-r*0.70, cy+r*0.30, cx-r*0.46, cy+r*0.46], fill=(250, 206, 196))
    d.ellipse([cx+r*0.46, cy+r*0.30, cx+r*0.70, cy+r*0.46], fill=(250, 206, 196))


def person(d, cx, gy, s, shirt, head_r, closed=False, step=0.0, mood='smile'):
    """서 있는/걷는 사람(앞모습). 팔은 몸 옆에 짧게. step: 걸음 흔들림(-1~1)."""
    leg = 130*s; torso = 160*s; hip = gy-leg; sh = hip-torso
    for k, dx in enumerate((-30*s, 30*s)):
        lift = max(0, step if k == 0 else -step)*14*s
        d.rounded_rectangle([cx+dx-22*s, hip-10*s, cx+dx+22*s, gy-lift], radius=int(20*s), fill=PANTS)
        d.ellipse([cx+dx-28*s, gy-18*s-lift, cx+dx+28*s, gy+8*s-lift], fill=SKIN)
    d.rounded_rectangle([cx-70*s, sh, cx+70*s, hip+18*s], radius=int(46*s), fill=shirt)
    for dx in (-1, 1):
        x0 = cx+dx*70*s
        d.rounded_rectangle([x0-20*s, sh+18*s, x0+20*s, sh+125*s], radius=int(20*s), fill=shirt)
        d.ellipse([x0-18*s, sh+113*s, x0+18*s, sh+147*s], fill=SKIN)
    face2(d, cx, sh-head_r+8*s, head_r, closed, mood)


def slide_side(d, x, gy, s):
    """옆에서 본 미끄럼틀."""
    top = gy-330*s
    d.rectangle([x-10*s, top, x+10*s, gy], fill=LADDER)
    d.rectangle([x+90*s, top, x+110*s, gy], fill=LADDER)
    for k in range(1, 6):
        y = top+k*55*s; d.line([x, y, x+100*s, y], fill=LADDER, width=int(12*s))
    d.rounded_rectangle([x-20*s, top-20*s, x+120*s, top+10*s], radius=int(12*s), fill=SLIDE_D)
    d.polygon([(x-10*s, top), (x-10*s, top+34*s), (x-300*s, gy-10*s), (x-340*s, gy-10*s), (x-340*s, gy-40*s)], fill=SLIDE)


# ---------------- 장면 1: 놀이터, 눈 감고 아빠한테 ----------------
S1 = int(3.8*F); GY1 = 900
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(0, GY1):
        d.line([0, y, W, y], fill=mix((196, 208, 232), (236, 230, 242), y/GY1))
    d.rectangle([0, GY1-10, W, H], fill=SAND)
    for k in range(9): d.ellipse([60+k*120, GY1+60+(k % 3)*40, 90+k*120, GY1+74+(k % 3)*40], fill=SAND_D)
    slide_side(d, 900, GY1, 0.95)
    person(d, 170, GY1, 1.0, DAD_SHIRT, 78, mood='smile')
    kx = 650-170*ease(t/3.4)
    person(d, kx, GY1+20, 0.72, KID_SHIRT, 66, closed=True, step=math.sin(t*6) if t < 3.4 else 0)
    return im


# ---------------- 장면 2: 위에서 본 놀이터 ----------------
S2 = int(15.0*F)
START = (520, 1000); DAD = (520, 260)
SL = (880, 420)        # 미끄럼틀 아래 끝
def path_a(u): return (START[0], START[1]+(DAD[1]+90-START[1])*u)
def path_b(u):
    p0, p1, p2 = START, (600, 640), (SL[0]-130, SL[1]+150)
    x = (1-u)**2*p0[0]+2*(1-u)*u*p1[0]+u**2*p2[0]
    y = (1-u)**2*p0[1]+2*(1-u)*u*p1[1]+u**2*p2[1]
    return x, y

def feet(d, path, u, col, nsteps=16):
    for k in range(nsteps):
        uk = (k+0.5)/nsteps
        if uk > u: break
        x, y = path(uk); x2, y2 = path(min(1, uk+0.01))
        ang = math.atan2(y2-y, x2-x); side = 1 if k % 2 else -1
        ox, oy = -math.sin(ang)*16*side, math.cos(ang)*16*side
        cx, cy = x+ox, y+oy
        d.ellipse([cx-11, cy-16, cx+11, cy+16], fill=col)

def slide_top(d):
    x, y = SL
    d.rounded_rectangle([x-70, y-330, x+70, y-210], radius=16, fill=LADDER)
    for k in range(4): d.line([x-60, y-310+k*28, x+60, y-310+k*28], fill=(176, 192, 226), width=8)
    d.rounded_rectangle([x-55, y-220, x+55, y+20], radius=40, fill=SLIDE)
    d.rounded_rectangle([x-30, y-200, x+30, y], radius=26, fill=(242, 196, 180))

def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), GRASS); d = ImageDraw.Draw(im)
    d.rounded_rectangle([120, 140, 1040, 1120], radius=120, fill=SAND)
    for (x, y) in ((260, 420), (330, 760), (760, 880), (950, 720), (240, 980)):
        d.ellipse([x, y, x+26, y+14], fill=SAND_D)
    slide_top(d)
    # 아빠(목표)
    person(d, DAD[0], DAD[1]+90, 0.62, DAD_SHIRT, 52)
    # A: 눈 뜨고 쭉 (1.0~5.0s)
    ua = ease((t-1.0)/4.0)
    fa = 1.0 if t < 6.0 else 1-0.55*ease((t-6.0)/0.8)
    feet(d, path_a, ua, mix(SAND, FOOT, fa))
    # B: 눈 감고 (7.0~12.0s)
    ub = ease((t-7.0)/5.0)
    if t >= 7.0: feet(d, path_b, ub, FOOT)
    if t < 6.4:
        x, y = path_a(ua); person(d, x, y+30, 0.42, KID_SHIRT, 44, step=math.sin(t*7) if 1.0 < t < 5.0 else 0)
    elif t >= 6.6:
        x, y = path_b(ub)
        person(d, x, y+30, 0.42, KID_SHIRT, 44, closed=(t < 12.4), step=math.sin(t*7) if 7.0 < t < 12.0 else 0,
               mood='wow' if t > 12.4 else 'smile')
    lab(im, '눈 뜨면 쭉!', (330, 620), LG, t, 2.0, 6.2)
    lab(im, '눈 감으면', (300, 850), LM, t, 7.4)
    lab(im, '조금씩 휘어', (880, 900), LT, t, 9.4)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/blind_walk_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('blindwalk', s1, S1, s2, S2, out,
              preview=[(s1, int(2.0*F), S1), (s2, int(4.0*F), S2), (s2, int(9.5*F), S2), (s2, int(14.0*F), S2)])
