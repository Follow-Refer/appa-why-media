"""내 손톱에 하얀 점 생겼어!(12/13): 상황(저녁 목욕 뒤 수건 쓴 아이가 손등을 들어 하얀 점을 보여 줌)
→ 답(큰 손가락: 장난감 블록에 쿵 → 그땐 아무것도 안 보임 → 해·달이 여러 번 지나고(몇 주 뒤) 하얀 점이 살 밑에서 나와
손톱을 타고 끝까지 올라감 → 손톱깎이로 싹둑, 점이 붙은 손톱 끝이 떨어짐).
사용: python3 example_nail_white_spot_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, FBW, LT, LM, LG

TILE_T, TILE_B = (214, 230, 240), (232, 240, 246)
TOWEL = (246, 200, 206); TOWEL_D = (230, 176, 186)
NAIL = (250, 214, 210); NAIL_EDGE = (252, 246, 240); LUNULA = (252, 236, 232)
SKIN_D = (236, 204, 176); SPOT = (255, 255, 255)
BLOCK = (246, 214, 140); BLOCK_D = (226, 186, 110)
CLIP = (190, 196, 214); CLIP_D = (160, 166, 190)


def comp(im, layer):
    return Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')


def tile_bg():
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for yy in range(H): d.line([(0, yy), (W, yy)], fill=mix(TILE_T, TILE_B, yy/H))
    for x in range(0, W, 135): d.line([(x, 0), (x, H)], fill=(222, 234, 242), width=3)
    for y in range(0, H, 135): d.line([(0, y), (W, y)], fill=(222, 234, 242), width=3)
    return im, d


def spot(d, x, y, r):
    d.ellipse([x-r*1.25, y-r*0.8, x+r*1.25, y+r*0.8], fill=SPOT, outline=(204, 160, 170), width=4)


# ---------------- 장면 1: 목욕 뒤, 손등의 하얀 점 ----------------
S1 = int(3.5*F)


def back_hand(d, cx, cy, s, spot_on):
    """손등(손톱 보임), 손가락 위로. cy = 손등 가운데."""
    fingers = ((-96, 190), (-32, 226), (32, 214), (96, 176))
    top = cy-120*s
    for dx, ln in fingers:
        fx = cx+dx*s; fw = 29*s; fy0 = top-ln*s
        d.rounded_rectangle([fx-fw, fy0, fx+fw, top+60*s], radius=int(fw), fill=SKIN)
        # 손톱
        d.rounded_rectangle([fx-fw*0.66, fy0+8*s, fx+fw*0.66, fy0+62*s], radius=int(fw*0.6), fill=NAIL)
        d.chord([fx-fw*0.5, fy0+44*s, fx+fw*0.5, fy0+76*s], 180, 360, fill=LUNULA)
    # 엄지(왼쪽 비스듬히, 짧게)
    d.rounded_rectangle([cx-178*s, cy-70*s, cx-118*s, cy+90*s], radius=int(30*s), fill=SKIN)
    d.rounded_rectangle([cx-130*s, top-6*s, cx+130*s, cy+130*s], radius=int(80*s), fill=SKIN)
    for dx in (-64, 0, 64):
        d.arc([cx+dx*s-16*s, top+6*s, cx+dx*s+16*s, top+30*s], 200, 340, fill=SKIN_D, width=3)
    if spot_on:
        fx = cx-32*s; fy0 = top-226*s
        spot(d, fx-4*s, fy0+30*s, 11*s)


def s1(i, n):
    t = i/F; im, d = tile_bg()
    d.text((W/2, 80), '손톱에 하얀 점!', font=FBW, fill=TXT, anchor='mm')
    # 아이: 머리에 수건, 몸은 수건 두름
    cx, cy, r = 330, 560, 150
    d.rounded_rectangle([cx-170, cy+120, cx+170, H+60], radius=90, fill=TOWEL)
    d.line([cx-120, cy+190, cx+40, cy+330], fill=TOWEL_D, width=10)
    face(d, cx, cy, r, 0, mood='wow' if t > 1.2 else 'smile')
    d.chord([cx-r-24, cy-r-40, cx+r+24, cy+r*0.2], 180, 360, fill=TOWEL)
    d.ellipse([cx+r-30, cy-r-10, cx+r+40, cy-r+60], fill=TOWEL_D)
    # 손: 어깨 쪽에서 위로 들어 올림(소매 없이 수건 밖으로 짧은 팔뚝)
    lift = ease(t/1.0)
    hx, hy, s = 760, 700-60*lift, 1.35
    d.rounded_rectangle([hx-70, hy+90, hx+70, H+60], radius=60, fill=SKIN)
    d.rounded_rectangle([hx-110, hy+300, hx+110, H+60], radius=70, fill=TOWEL)
    back_hand(d, hx, hy, s, True)
    fx = hx-32*s; fy = hy-120*s-226*s+30*s
    lab(im, '하얀 점', (fx+300, fy+150), LM, t, 1.4)
    return im


# ---------------- 장면 2: 큰 손가락 ----------------
S2 = int(14.5*F)
FX = 560                     # 손가락 가운데 x
FW = 128                     # 손가락 반폭
TIP = 230                    # 손끝 살 위쪽
NB = 640                     # 손톱 뿌리(살 주름) y
NW = 96                      # 손톱 반폭
T_BUMP = (0.6, 1.6)
T_WEEKS = (2.6, 6.0)         # 해·달이 지나감
T_RISE = (3.6, 10.0)         # 점이 살 밑에서 나와 끝까지
T_CLIP = (10.6, 11.8)
EDGE0, EDGE1 = 222, 150      # 손톱 끝(하얀 자유연) 위치: 자라면서 위로
CUT_Y = 214


def sky_icon(d, t):
    """오른쪽 위 작은 동그라미 안에서 해·달이 번갈아 지나감."""
    cx, cy, R = 230, 270, 92
    k = ease((t-T_WEEKS[0])/(T_WEEKS[1]-T_WEEKS[0]))
    a = min(1, max(0, (t-T_WEEKS[0]+0.5)/0.5))
    if a <= 0: return
    ph = k*4    # 해→달 두 번씩
    day = math.cos(ph*math.pi) > 0
    bg = (206, 226, 246) if day else (120, 128, 180)
    d.ellipse([cx-R, cy-R, cx+R, cy+R], fill=bg, outline=(255, 255, 255), width=6)
    u = (ph % 1)
    ox = cx-60+120*u; oy = cy+30-60*math.sin(u*math.pi)
    if day:
        d.ellipse([ox-26, oy-26, ox+26, oy+26], fill=(246, 206, 120))
    else:
        d.ellipse([ox-24, oy-24, ox+24, oy+24], fill=(250, 238, 190))
        d.ellipse([ox-10, oy-30, ox+32, oy+16], fill=bg)


def s2(i, n):
    t = i/F; im, d = tile_bg()
    d.text((W/2, 80), '언제 생겼지?', font=FBW, fill=TXT, anchor='mm')
    # 쿵: 블록 쪽으로 살짝 갔다가 돌아옴
    bk = 0.0
    if T_BUMP[0] <= t <= T_BUMP[1]:
        u = (t-T_BUMP[0])/(T_BUMP[1]-T_BUMP[0]); bk = math.sin(u*math.pi)
    fx = FX-44*bk
    # 장난감 블록(왼쪽)
    d.rounded_rectangle([170, 520, 360, 710], radius=22, fill=BLOCK)
    d.rounded_rectangle([170, 520, 360, 556], radius=18, fill=BLOCK_D)
    d.ellipse([235, 590, 295, 650], fill=(250, 232, 180))
    # 손가락
    d.rounded_rectangle([fx-FW, TIP, fx+FW, H+80], radius=FW, fill=SKIN)
    for yy in (820, 860):
        d.arc([fx-60, yy-14, fx+60, yy+14], 200, 340, fill=SKIN_D, width=4)
    # 손톱 끝(자유연)이 자라며 위로
    g = ease((t-T_RISE[0])/(T_RISE[1]-T_RISE[0]))
    edge = EDGE0+(EDGE1-EDGE0)*g
    cut = t >= T_CLIP[0]+0.55
    top = max(edge, CUT_Y) if cut else edge
    # 자유연(손끝 위로 나온 하얀 부분)
    d.rounded_rectangle([fx-NW, top, fx+NW, TIP+80], radius=int(NW*0.9), fill=NAIL_EDGE)
    # 손톱판
    d.rounded_rectangle([fx-NW, TIP+40, fx+NW, NB+30], radius=int(NW*0.7), fill=NAIL)
    d.rounded_rectangle([fx-NW+10, TIP+48, fx+NW-10, TIP+90], radius=30, fill=(252, 226, 222))
    # 반달
    d.chord([fx-62, NB-60, fx+62, NB+40], 180, 360, fill=LUNULA)
    # 하얀 점: 살 주름 밑(NB+40)에서 출발해 손톱을 타고 끝까지
    sy = (NB+40)+((edge+26)-(NB+40))*g
    show_spot = not cut or sy < CUT_Y
    if t >= T_RISE[0] and not cut:
        spot(d, fx-14, sy, 15)
    # 살 주름(손톱 뿌리를 덮음): 점이 이 밑에서 나옴
    d.rounded_rectangle([fx-FW, NB+20, fx+FW, NB+120], radius=40, fill=SKIN)
    d.arc([fx-NW-6, NB-4, fx+NW+6, NB+50], 200, 340, fill=SKIN_D, width=6)
    # 쿵 반짝
    if T_BUMP[0]+0.3 <= t <= T_BUMP[1]+0.6:
        a = 1-abs((t-T_BUMP[0]-0.8)/0.9)
        if a > 0:
            cx0, cy0 = fx-FW-4, NB+20
            for k in range(5):
                ang = math.radians(130+k*25); r0, r1 = 30, 30+40*a
                d.line([cx0+math.cos(ang)*r0, cy0-math.sin(ang)*r0, cx0+math.cos(ang)*r1, cy0-math.sin(ang)*r1],
                       fill=(246, 190, 120), width=8)
    sky_icon(d, t)
    # 손톱깎이: 오른쪽에서 들어와 손톱 끝을 싹둑
    if t >= T_CLIP[0]-0.8:
        cin = ease((t-(T_CLIP[0]-0.8))/0.8); cout = ease((t-(T_CLIP[1]+0.3))/0.8)
        x0 = W+40-(W+40-(fx+NW-10))*cin+900*cout
        close = ease((t-T_CLIP[0])/0.4) if t < T_CLIP[0]+0.6 else 1-ease((t-T_CLIP[0]-0.6)/0.4)
        gap = 34*(1-close)
        d.rounded_rectangle([x0, CUT_Y-14-gap-10, x0+300, CUT_Y-14-gap+10], radius=10, fill=CLIP)
        d.rounded_rectangle([x0, CUT_Y+14+gap-10, x0+300, CUT_Y+14+gap+10], radius=10, fill=CLIP_D)
        d.ellipse([x0+250, CUT_Y-30, x0+310, CUT_Y+30], fill=CLIP_D)
    # 잘린 조각(점 붙은 손톱 끝)이 떨어짐
    if cut:
        u = t-(T_CLIP[0]+0.55)
        dy = 600*ease(min(1, u/1.6)); dx = 260*ease(min(1, u/1.6))
        a = max(0, 1-max(0, u-1.2)/0.6)
        if a > 0:
            layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer); A = int(255*a)
            px, py = fx+dx, dy
            ld.chord([px-NW, EDGE1+py, px+NW, CUT_Y+60+py], 180, 360, fill=NAIL_EDGE+(A,), outline=(230, 222, 226, A), width=3)
            ld.ellipse([px-14-19, EDGE1+26+py-12, px-14+19, EDGE1+26+py+12], fill=(255, 255, 255, A), outline=(204, 160, 170, A), width=4)
            im = comp(im, layer)
    lab(im, '쿵!', (265, 790), LT, t, T_BUMP[0]+0.5, T_WEEKS[0]+0.4)
    lab(im, '몇 주 뒤', (230, 420), LM, t, T_WEEKS[0]+0.3)
    lab(im, '싹둑', (860, 330), LG, t, T_CLIP[0]+0.5)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/nail_spot_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('nailspot', s1, S1, s2, S2, out,
              preview=[(s1, int(2.8*F), S1), (s2, int(1.1*F), S2), (s2, int(6.5*F), S2), (s2, int(11.6*F), S2)])
