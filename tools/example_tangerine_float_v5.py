"""귤이 둥둥 떠! 근데 껍질 깐 건 가라앉았어!(12/3): 상황(저녁 목욕, 껍질째 귤은 둥둥, 깐 귤은 쏙)
→ 답(투명 그릇: 구명조끼 입은 곰인형과 껍질 입은 귤이 나란히 둥둥 → 귤이 껍질 조끼를 벗자 알맹이는 쏙, 껍질은 둥둥).
사용: python3 example_tangerine_float_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, HAIR, FBW, LT, LM, LG
from example_tangerine_strings_v5 import peeled, ORANGE, ORANGE_D, PEEL_PALE

PEEL = (246, 168, 92); PEEL_D = (226, 140, 74); PITH = (255, 246, 230)
WATER = (190, 218, 240); GLASS = (200, 210, 230)
TUB = (250, 250, 252); TUB_D = (222, 226, 238); TILE = (226, 234, 242); TILE_L = (236, 242, 248)
BEAR = (214, 180, 146); BEAR_D = (188, 152, 120); VEST = (246, 196, 110); VEST_D = (226, 170, 90)
BUB = (255, 255, 255)


def whole(d, cx, cy, r):
    """껍질째 귤: 주황 공 + 작은 점 + 꼭지."""
    d.ellipse([cx-r*1.06, cy-r, cx+r*1.06, cy+r], fill=PEEL)
    d.ellipse([cx-r*0.6, cy-r*0.75, cx-r*0.1, cy-r*0.4], fill=(250, 196, 140))
    for k in range(9):
        a = k*2.1; rr = r*(0.3+0.5*((k*37) % 10)/10)
        x, y = cx+math.cos(a)*rr, cy+math.sin(a)*rr*0.9
        d.ellipse([x-3, y-3, x+3, y+3], fill=PEEL_D)
    d.ellipse([cx-r*0.12, cy-r-r*0.06, cx+r*0.12, cy-r+r*0.12], fill=(130, 176, 146))


def water_overlay(im, box, surf_y, alpha=0.42, waves=None, t=0):
    """물: 수면 아래만 옅은 하늘색으로 덮음(속이 비쳐 보임)."""
    x0, y0, x1, y1 = box
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    pts = [(x0, y1)]
    for x in range(int(x0), int(x1)+1, 10):
        yy = surf_y + 5*math.sin(x/60+t*2.2)
        pts.append((x, yy))
    pts.append((x1, y1))
    d.polygon(pts, fill=WATER+(int(255*alpha),))
    d.line(pts[1:-1], fill=(150, 186, 222, 255), width=5)
    return layer


def bob(t, ph=0):
    return 6*math.sin(t*2.0+ph)


# ---------------- 장면 1: 저녁 목욕 ----------------
S1 = int(4.0*F)
SURF1 = 650
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), TILE); d = ImageDraw.Draw(im)
    for x in range(0, W, 120):
        for y in range(0, 620, 120):
            d.rectangle([x+4, y+4, x+116, y+116], fill=TILE_L)
    d.text((W/2, 80), '귤이 둥둥 떠!', font=FBW, fill=TXT, anchor='mm')
    # 욕조 뒷벽(안쪽)
    d.rounded_rectangle([60, 560, 1020, 1060], radius=80, fill=TUB_D)
    # 아이: 어깨까지 물속
    d.rounded_rectangle([410, 590, 670, 800], radius=100, fill=SKIN)
    face(d, 540, 470, 125, 0, mood='wow' if t > 2.0 else 'smile')
    # 손(어깨 옆에 짧게) — 처음엔 깐 귤을 들고 있음
    hx, hy = 690, 610
    d.ellipse([hx-34, hy-34, hx+34, hy+34], fill=SKIN)
    # 껍질째 귤: 둥둥
    whole(d, 270, SURF1+8+bob(t), 62)
    # 깐 귤: 손에서 떨어져 쏙 가라앉음
    k = ease((t-0.9)/1.6)
    px, py = 790, 600 + (900-600)*k
    peeled(d, px, py, 58, strands=False)
    if t < 0.9:
        d.ellipse([hx-30, hy-26, hx+30, hy+34], fill=SKIN)
    layer = water_overlay(im, (60, 0, 1020, 1060), SURF1, 0.45, t=t)
    im = Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB'); d = ImageDraw.Draw(im)
    # 욕조 앞 테두리(낮게)
    d.rounded_rectangle([40, 960, 1040, 1080], radius=40, fill=TUB)
    # 퐁당 동그라미
    if 1.3 < t < 2.6:
        u = (t-1.3)/1.3
        d.ellipse([px-40-70*u, SURF1-8-10*u, px+40+70*u, SURF1+8+10*u], outline=(255, 255, 255), width=4)
    lab(im, '둥둥', (270, 540), LM, t, 0.6)
    lab(im, '쏙?', (860, 820), LT, t, 2.4)
    return im


# ---------------- 장면 2: 투명 그릇 ----------------
S2 = int(13.0*F)
SURF = 520; BOT = 930; BX0, BX1 = 70, 1010
GX = 680; GR = 120

def bear(d, cx, cy):
    """물에 뜬 곰인형(머리+몸), 구명조끼."""
    d.rounded_rectangle([cx-95, cy-40, cx+95, cy+150], radius=80, fill=BEAR)
    d.rounded_rectangle([cx-100, cy-20, cx+100, cy+110], radius=40, fill=VEST)
    d.line([cx, cy-20, cx, cy+110], fill=VEST_D, width=6)
    for yy in (cy+20, cy+70): d.line([cx-100, yy, cx+100, yy], fill=VEST_D, width=8)
    hr = 82; hy = cy-100
    for sx in (-1, 1):
        d.ellipse([cx+sx*62-30, hy-hr-10, cx+sx*62+30, hy-hr+50], fill=BEAR)
        d.ellipse([cx+sx*62-15, hy-hr+5, cx+sx*62+15, hy-hr+35], fill=BEAR_D)
    d.ellipse([cx-hr, hy-hr, cx+hr, hy+hr], fill=BEAR)
    d.ellipse([cx-34, hy+8, cx+34, hy+56], fill=(236, 214, 190))
    d.ellipse([cx-10, hy+14, cx+10, hy+30], fill=INK)
    for sx in (-1, 1): d.ellipse([cx+sx*32-8, hy-24, cx+sx*32+8, hy-6], fill=INK)
    d.arc([cx-14, hy+24, cx+14, hy+46], 20, 160, fill=INK, width=4)


def shell(d, cx, cy, r, sx, open_k):
    """반쪽 껍질. open_k 0: 귤을 감싼 반쪽 / 1: 옆으로 떨어져 오목하게 뜬 반쪽(속 하얀 면+공기 방울)."""
    if open_k <= 0.001:
        return
    # 반쪽 컵: 바깥 주황, 안쪽 하얀 면, 작은 공기 방울
    w = r*1.06; h = r*0.9
    d.chord([cx-w, cy-h, cx+w, cy+h], 0, 180, fill=PEEL)
    d.chord([cx-w+16, cy-h+16, cx+w-16, cy+h-16], 0, 180, fill=PITH)
    for k in range(10):
        a = math.pi*(0.12+0.76*k/9)
        rr = h-30
        x, y = cx+math.cos(a)*(w-30)*0.9, cy+math.sin(a)*rr*0.85
        q = 7+3*(k % 2)
        d.ellipse([x-q, y-q, x+q, y+q], outline=(206, 220, 238), width=3, fill=BUB)


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), (240, 238, 246)); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '껍질을 벗기면?', font=FBW, fill=TXT, anchor='mm')
    # 그릇 뒷면
    d.rounded_rectangle([BX0, 300, BX1, BOT], radius=90, fill=(248, 248, 252), outline=GLASS, width=10)
    # 곰인형
    bear(d, 250, SURF+12+bob(t, 1.0))
    # 귤: 껍질 벗기기 (2.6~4.6초), 알맹이 가라앉기 (5.0~8.6초)
    ok = ease((t-2.6)/2.0)
    sk = ease((t-5.0)/3.6)
    gy = SURF+10+bob(t)*(1-sk) + (BOT-GR*0.95-(SURF+10))*sk
    if ok < 0.02:
        whole(d, GX, gy, GR)
    else:
        # 껍질 반쪽 둘: 옆으로 벌어지며 오목하게 둥둥
        peeled(d, GX, gy, GR*0.92, strands=False)
        for sx in (-1, 1):
            shell(d, GX+sx*(40+160*ok), SURF-58+bob(t, sx*1.3), 95, sx, ok)
    layer = water_overlay(im, (BX0+6, 0, BX1-6, BOT-6), SURF, 0.40, t=t)
    # 그릇 모양 밖은 지움
    mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).rounded_rectangle([BX0+6, 300, BX1-6, BOT-6], radius=84, fill=255)
    clear = Image.new('RGBA', im.size, (0, 0, 0, 0))
    layer = Image.composite(layer, clear, mask)
    im = Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB'); d = ImageDraw.Draw(im)
    d.rounded_rectangle([BX0, 300, BX1, BOT], radius=90, outline=GLASS, width=10)
    d.line([BX0+40, 360, BX0+40, BOT-80], fill=(255, 255, 255), width=8)
    lab(im, '구명조끼', (250, 250), LM, t, 1.0)
    lab(im, '귤 구명조끼', (GX, 250), LT, t, 1.8, 8.4)
    lab(im, '둥둥', (GX+160, 250), LM, t, 8.8)
    lab(im, '쏙', (GX, 1000), LT, t, 7.6)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/tangerine_float_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('tanfloat', s1, S1, s2, S2, out,
              preview=[(s1, int(3.0*F), S1), (s2, int(2.0*F), S2), (s2, int(5.5*F), S2), (s2, int(12.5*F), S2)])
