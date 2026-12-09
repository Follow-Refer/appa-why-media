"""내 손에 불 켜졌어! 빨개!(12/10): 상황(잠자리, 이불 속 아이가 손전등에 손바닥을 덮자 손이 빨갛게 빛남)
→ 답(손전등 하얀 빛 = 빨강·초록·파랑 빛 공이 같이 나감 → 손을 덮으면 초록·파랑 공은 손 안에서 냠냠 사라지고 빨강 공만 손 밖으로 쏙 나옴, 손이 빨갛게 빛남).
사용: python3 example_hand_glow_v5.py out.mp4 [preview.png]"""
import sys, math, random
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from PIL import ImageFilter
from example_yawn_catch_v5 import face, lab, FBW, LT, LM, LG

GLOW = (236, 112, 104); GLOW_HI = (250, 150, 128)
B_R = (238, 120, 112); B_G = (124, 196, 140); B_B = (120, 150, 230)
TORCH = (246, 214, 140); TORCH_D = (222, 186, 110); LENS = (255, 252, 236)
NIGHT_T, NIGHT_B = (92, 96, 146), (140, 136, 182)
SLEEVE = (246, 200, 150); SLEEVE_D = (226, 176, 128)
BLANKET = (196, 214, 236); BLANKET_D = (170, 192, 222)


def composite(im, layer):
    return Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')


def hand_masks(cx, cy, s):
    """손바닥이 보이는 펼친 손(손가락 위). cy=손바닥 가운데. (전체, 손가락만) 마스크."""
    full = Image.new('L', (W, H), 0); fing = Image.new('L', (W, H), 0)
    df = ImageDraw.Draw(full); dg = ImageDraw.Draw(fing)
    pw, ph = 280*s, 300*s
    top = cy-ph/2
    for k, (dx, ln) in enumerate(((-105, 200), (-35, 236), (35, 226), (105, 186))):
        fx = cx+dx*s; fw = 31*s; fy0 = top-ln*s+20*s
        for dd in (df, dg):
            dd.rounded_rectangle([fx-fw, fy0, fx+fw, top+90*s], radius=int(fw), fill=255)
    # 엄지: 왼쪽 아래에서 비스듬히
    th = Image.new('L', (int(80*s), int(210*s)), 0)
    ImageDraw.Draw(th).rounded_rectangle([0, 0, 80*s-1, 210*s-1], radius=int(38*s), fill=255)
    th = th.rotate(38, expand=True)
    tx, ty = int(cx-pw/2-th.width*0.62), int(cy-th.height*0.42)
    full.paste(255, (tx, ty), th); fing.paste(255, (tx, ty), th)
    df.rounded_rectangle([cx-pw/2, top, cx+pw/2, top+ph], radius=int(100*s), fill=255)
    # 손목(아래로 짧게, 소매에 들어감)
    df.rounded_rectangle([cx-95*s, top+ph-60*s, cx+95*s, top+ph+140*s], radius=int(40*s), fill=255)
    return full, fing


def draw_hand(im, cx, cy, s, g, halo=True):
    """g: 0(그냥 손) ~ 1(빨갛게 빛남)."""
    full, fing = hand_masks(cx, cy, s)
    if halo and g > 0.02:
        hb = full.filter(ImageFilter.GaussianBlur(40*s))
        layer = Image.new('RGBA', im.size, GLOW_HI+(0,))
        layer.putalpha(hb.point(lambda v: int(v*0.75*g)))
        im = composite(im, layer)
    base = Image.new('RGB', im.size, mix(SKIN, GLOW, 0.85*g))
    im.paste(base, (0, 0), full)
    tip = Image.new('RGB', im.size, mix(SKIN, GLOW_HI, 0.95*g))
    im.paste(tip, (0, 0), fing.filter(ImageFilter.GaussianBlur(3)))
    # 손바닥 가운데는 두꺼워서 조금 어둡게
    if g > 0.02:
        pal = Image.new('L', (W, H), 0)
        ImageDraw.Draw(pal).ellipse([cx-90*s, cy-60*s, cx+90*s, cy+110*s], fill=int(110*g))
        pal = pal.filter(ImageFilter.GaussianBlur(40*s))
        dark = Image.new('RGB', im.size, (176, 84, 92))
        im.paste(dark, (0, 0), Image.composite(pal, Image.new('L', (W, H), 0), full))
    return im


def sleeve(d, cx, top, s, bottom=H+20):
    d.rounded_rectangle([cx-118*s, top, cx+118*s, bottom], radius=int(50*s), fill=SLEEVE)
    d.rounded_rectangle([cx-124*s, top, cx+124*s, top+46*s], radius=int(22*s), fill=SLEEVE_D)


def torch(d, lx, ly, ang, s, on):
    """손전등: (lx,ly)=전구 쪽 끝 가운데, ang=손잡이가 향하는 방향(라디안)."""
    ux, uy = math.cos(ang), math.sin(ang); px, py = -uy, ux
    def P(a, b): return (lx+ux*a*s+px*b*s, ly+uy*a*s+py*b*s)
    d.polygon([P(0, -70), P(0, 70), P(80, 44), P(80, -44)], fill=TORCH_D)
    d.polygon([P(76, -40), P(76, 40), P(300, 40), P(300, -40)], fill=TORCH)
    d.polygon([P(150, -42), P(150, 42), P(170, 42), P(170, -42)], fill=TORCH_D)
    d.polygon([P(-6, -70), P(-6, 70), P(6, 70), P(6, -70)], fill=LENS if on else (230, 226, 214))


def ball(ld, x, y, r, col, a):
    if a <= 0 or r <= 0: return
    A = int(255*max(0, min(1, a)))
    ld.ellipse([x-r, y-r, x+r, y+r], fill=col+(A,))
    ld.ellipse([x-r*0.45, y-r*0.6, x-r*0.05, y-r*0.2], fill=(255, 255, 255, int(A*0.6)))


def night_bg():
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for yy in range(H): d.line([(0, yy), (W, yy)], fill=mix(NIGHT_T, NIGHT_B, yy/H))
    return im, d


# ---------------- 장면 1: 잠자리, 이불 속 손전등 ----------------
S1 = int(3.5*F)
T_ON1 = 1.0
def s1(i, n):
    t = i/F; im, d = night_bg()
    d.text((W/2, 80), '내 손에 불 켜졌어!', font=FBW, fill=(244, 240, 252), anchor='mm')
    d.rounded_rectangle([60, 170, 290, 360], radius=30, fill=(80, 88, 138))
    d.ellipse([190, 200, 260, 270], fill=(250, 236, 180)); d.ellipse([210, 192, 272, 258], fill=(80, 88, 138))
    # 베개 + 아이 얼굴 + 이불
    d.rounded_rectangle([90, 560, 470, 690], radius=50, fill=(236, 232, 244))
    face(d, 290, 600, 120, 0, mood='wow' if t > T_ON1+0.4 else 'smile')
    d.rounded_rectangle([0, 700, W, H+40], radius=60, fill=BLANKET)
    for x in range(60, W, 170): d.line([x, 720, x-40, H], fill=BLANKET_D, width=8)
    on = t >= T_ON1; g = ease((t-T_ON1)/0.8)
    # 아이 손(앞쪽, 크게): 손전등은 손바닥 뒤, 손잡이는 오른쪽 아래로
    hx, hy, s = 700, 470, 0.92
    torch(d, hx+10, hy+40, math.radians(55), 0.9, on)
    im = draw_hand(im, hx, hy, s, g)
    d = ImageDraw.Draw(im)
    sleeve(d, hx, hy+150*s+115*s, s, 760)
    d.rounded_rectangle([0, 740, W, H+40], radius=60, fill=BLANKET)
    for x in range(60, W, 170): d.line([x, 760, x-40, H], fill=BLANKET_D, width=8)
    lab(im, '손: 빨개!', (hx, 900), LT, t, T_ON1+0.9)
    return im


# ---------------- 장면 2: 빛 공 세 가지 → 손이 냠냠, 빨강만 쏙 ----------------
S2 = int(14.5*F)
CX, CY, HS = 540, 540, 1.15
LX, LY = 540, 640                 # 전구 위치(손바닥 뒤)
T_ON = 0.6; A_END = 3.4           # A: 손 없이 빛 공이 위로
T_HAND = (3.4, 4.8)               # B: 손이 내려와 전구를 덮음
EMIT = (5.0, 10.6)                # C: 손 안에서 빛 공
random.seed(7)
A_BALLS = [(T_ON+0.2+k*0.42, (B_R, B_G, B_B)[k % 3], random.uniform(-60, 60)) for k in range(7)]
C_BALLS = []
for k in range(26):
    t0 = EMIT[0]+k*(EMIT[1]-EMIT[0])/26
    col = (B_R, B_G, B_B)[k % 3]
    ang = random.uniform(0, 2*math.pi)
    if col == B_R:   # 빨강: 손가락·가장자리 쪽으로 가서 밖으로(앞으로) 쏙
        tgt = random.choice([(CX-120, 300), (CX-40, 250), (CX+40, 260), (CX+120, 310), (CX-200, 520), (CX+150, 560)])
    else:
        tgt = (LX+math.cos(ang)*random.uniform(70, 130), LY-60+math.sin(ang)*random.uniform(50, 110))
    C_BALLS.append((t0, col, tgt, random.uniform(0, 6.28)))


def s2(i, n):
    t = i/F; im, d = night_bg()
    d.text((W/2, 80), '왜 빨간색만?', font=FBW, fill=(244, 240, 252), anchor='mm')
    on = t >= T_ON
    hand_y = -520+(CY+520)*ease((t-T_HAND[0])/(T_HAND[1]-T_HAND[0]))
    # 손전등(손잡이 아래 오른쪽)
    torch(d, LX, LY, math.radians(62), 1.0, on)
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    # A: 손 없이 하얀 빛 = 세 가지 공이 같이 위로
    if on and t < T_HAND[1]+0.3:
        cone = Image.new('L', (W, H), 0)
        ImageDraw.Draw(cone).polygon([(LX-60, LY-10), (LX+60, LY-10), (LX+230, 120), (LX-230, 120)], fill=110)
        cone = cone.filter(ImageFilter.GaussianBlur(30))
        k = ease((t-T_ON)/0.5)*(1-ease((t-T_HAND[0]-0.6)/0.8))
        wl = Image.new('RGBA', im.size, (255, 250, 230, 0)); wl.putalpha(cone.point(lambda v: int(v*k)))
        im = composite(im, wl)
        for t0, col, dx in A_BALLS:
            u = t-t0
            if u < 0 or u > 2.6: continue
            y = LY-30-u*200; x = LX+dx*u/2.6+12*math.sin(u*5)
            ball(ld, x, y, 26, col, min(1, u/0.3)*min(1, (2.6-u)/0.5))
    # 손
    g = ease((t-EMIT[0]-0.6)/3.0)
    im = composite(im, layer)
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    if hand_y > -300:
        im = draw_hand(im, CX, hand_y, HS, g)
        d = ImageDraw.Draw(im)
        sleeve(d, CX, hand_y+150*HS+120*HS, HS)
    # C: 손 안 빛 공
    for t0, col, tgt, ph in C_BALLS:
        u = t-t0
        if u < 0: continue
        if col == B_R:
            dur = 2.0
            if u > dur+1.0: continue
            k = ease(min(1, u/dur))
            x = LX+(tgt[0]-LX)*k+18*math.sin(u*6+ph)*(1-k)
            y = LY-30+(tgt[1]-LY+30)*k
            if u <= dur:
                ball(ld, x, y, 28, col, min(1, u/0.3))
            else:   # 밖으로(앞으로) 쏙: 커지며 사라짐
                v = (u-dur)/1.0
                ball(ld, x, y-40*v, 28+34*v, col, 1-v)
        else:
            dur = 1.3
            if u > dur+0.5: continue
            k = ease(min(1, u/dur))
            x = LX+(tgt[0]-LX)*k+14*math.sin(u*7+ph); y = LY-30+(tgt[1]-LY+30)*k
            if u <= dur:
                ball(ld, x, y, 28, col, min(1, u/0.3))
            else:   # 냠: 작아지며 사라짐
                v = (u-dur)/0.5
                ball(ld, x, y, 28*(1-v), col, 1-v)
    im = composite(im, layer)
    lab(im, '하얀 빛', (LX+260, 330), (200, 196, 214), t, T_ON+0.6, T_HAND[0]+0.4)
    lab(im, '피가 냠냠', (CX+300, 900), LG, t, EMIT[0]+1.6)
    lab(im, '빨강만 쏙', (CX+330, 250), LT, t, EMIT[0]+2.8)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/hand_glow_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('handglow', s1, S1, s2, S2, out,
              preview=[(s1, int(2.6*F), S1), (s2, int(2.2*F), S2), (s2, int(6.6*F), S2), (s2, int(9.2*F), S2)])
