"""손바닥이 노래!(2027-01-01): 상황(저녁 목욕, 거품 낸 손바닥이 노란데 안 지워짐) → 답(귤을 하나씩 먹을수록 아이 손바닥만 천천히 노래지고, 아빠 손은 그대로, 눈 흰자는 하얀 그대로).
사용: python3 example_tangerine_palms_v5.py out.mp4 [preview.png]"""
import sys, math, random
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, HAIR, MOUTH

FBW = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 58, index=1)
LT = (232, 150, 120); LM = (140, 160, 210); LY = (230, 180, 90)
TILE = (226, 236, 240); TILE_L = (208, 222, 230)
TUB = (250, 250, 252); TUB_D = (222, 226, 236); WATER_T = (196, 222, 238)
PALM_Y = (246, 210, 130)          # 귤 색이 든 손바닥
ORANGE = (244, 172, 96); ORANGE_D = (226, 150, 80); LEAF = (150, 196, 150)
BOWL = (214, 232, 244); BOWL_D = (186, 208, 228)
BG2 = (244, 240, 234)


def hand(d, cx, cy, s, palm_col, arm_col=SKIN):
    """손바닥이 보이는 손(손가락 위로). 팔은 아래로 화면 밖."""
    d.rounded_rectangle([cx-62*s, cy+60*s, cx+62*s, H+40], radius=int(50*s), fill=arm_col)
    # 엄지(왼쪽으로 비스듬히)
    th = Image.new('RGBA', (int(80*s)+4, int(170*s)+4), (0, 0, 0, 0))
    ImageDraw.Draw(th).rounded_rectangle([2, 2, int(80*s)+2, int(170*s)+2], radius=int(40*s), fill=palm_col)
    th = th.rotate(36, expand=True, resample=Image.BICUBIC)
    return th


def draw_hand(im, cx, cy, s, palm_col):
    d = ImageDraw.Draw(im)
    th = hand(d, cx, cy, s, palm_col)
    im.paste(th, (int(cx-225*s), int(cy-94*s)), th); d = ImageDraw.Draw(im)
    d.rounded_rectangle([cx-95*s, cy-70*s, cx+95*s, cy+110*s], radius=int(80*s), fill=palm_col)
    for dx, L in ((-66, 150), (-22, 178), (22, 170), (66, 130)):
        fx = cx+dx*s
        d.rounded_rectangle([fx-21*s, cy-50*s-L*s, fx+21*s, cy-20*s], radius=int(21*s), fill=palm_col)
    d.arc([cx-70*s, cy-10*s, cx+70*s, cy+70*s], 200, 330, fill=mix(palm_col, (200, 150, 120), 0.35), width=max(3, int(4*s)))
    return d


def tangerine(d, x, y, r):
    d.ellipse([x-r, y-r*0.9, x+r, y+r*0.9], fill=ORANGE)
    d.ellipse([x-r*0.45, y-r*0.6, x-r*0.1, y-r*0.3], fill=(250, 200, 140))
    d.ellipse([x-r*0.12, y-r*1.0, x+r*0.12, y-r*0.78], fill=(150, 170, 120))
    d.ellipse([x+r*0.05, y-r*1.15, x+r*0.55, y-r*0.85], fill=LEAF)


def eye_face(d, cx, cy, r, mood='smile'):
    """눈 흰자가 잘 보이는 얼굴."""
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN)
    d.chord([cx-r-2, cy-r-6, cx+r+2, cy+r*0.30], 180, 360, fill=HAIR)
    ey = cy+r*0.12
    for sx in (cx-r*0.38, cx+r*0.38):
        d.ellipse([sx-r*0.22, ey-r*0.16, sx+r*0.22, ey+r*0.16], fill=(255, 255, 255), outline=(200, 196, 210), width=3)
        d.ellipse([sx-r*0.09, ey-r*0.11, sx+r*0.09, ey+r*0.11], fill=INK)
        d.ellipse([sx-r*0.03, ey-r*0.08, sx+r*0.02, ey-r*0.03], fill=(255, 255, 255))
    my = cy+r*0.55
    if mood == 'wow':
        d.ellipse([cx-r*0.12, my-r*0.06, cx+r*0.12, my+r*0.16], fill=MOUTH)
    else:
        d.arc([cx-r*0.22, my-r*0.14, cx+r*0.22, my+r*0.12], 20, 160, fill=LIP, width=max(3, int(r*0.06)))
    d.ellipse([cx-r*0.74, cy+r*0.34, cx-r*0.50, cy+r*0.50], fill=(250, 206, 196))
    d.ellipse([cx+r*0.50, cy+r*0.34, cx+r*0.74, cy+r*0.50], fill=(250, 206, 196))


def bubbles(d, pts):
    for bx, by, r in pts:
        d.ellipse([bx-r, by-r, bx+r, by+r], fill=(252, 253, 255), outline=(220, 232, 242), width=3)


# ---------------- 장면 1: 저녁 목욕 ----------------
S1 = int(4.0*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), TILE); d = ImageDraw.Draw(im)
    for x in range(0, W, 120): d.line([x, 0, x, H], fill=TILE_L, width=3)
    for y in range(0, H, 120): d.line([0, y, W, y], fill=TILE_L, width=3)
    d.text((W/2, 80), '손바닥이 노래!', font=FBW, fill=TXT, anchor='mm')
    d.rounded_rectangle([340, 560, 580, 760], radius=70, fill=SKIN)       # 몸
    lift = ease((t-0.2)/1.0)
    hx, hy = 650, 560-120*lift
    d.line([560, 620, hx, hy+40], fill=SKIN, width=52)                    # 짧은 팔
    pc = mix(SKIN, PALM_Y, 0.85)
    d.ellipse([hx-48, hy-6, hx+48, hy+80], fill=pc)
    for dx, L in ((-33, 62), (-11, 74), (11, 72), (33, 60)):
        d.rounded_rectangle([hx+dx-11, hy-L+10, hx+dx+11, hy+20], radius=11, fill=pc)
    # 손 위 비누 거품: 문질러도 노란색 그대로(거품이 왔다 갔다)
    rub = math.sin(t*5)*10 if t > 1.4 else 0
    if t > 1.2:
        a = min(1, (t-1.2)/0.5)
        bubbles(d, [(hx-30+rub, hy+70, 14*a), (hx+28-rub, hy+78, 12*a), (hx+2+rub, hy+90, 16*a)])
    eye_face(d, 460, 450, 112, 'wow' if t > 1.6 else 'smile')
    d.rounded_rectangle([90, 660, 990, 1020], radius=70, fill=TUB)
    d.rounded_rectangle([90, 660, 990, 700], radius=20, fill=TUB_D)
    d.rounded_rectangle([130, 640, 950, 690], radius=24, fill=WATER_T)
    bubbles(d, [(220, 650, 18), (270, 638, 14), (800, 652, 16), (850, 640, 12)])
    return im


# ---------------- 장면 2: 귤을 먹을수록 ----------------
S2 = int(14.0*F)
BOWL_X, BOWL_Y = 810, 390
SLOTS = [(-70, -20), (0, -30), (70, -20), (-35, -80), (35, -80), (0, -135)]
def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BG2); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '귤을 먹으면?', font=FBW, fill=TXT, anchor='mm')
    # 아이 얼굴(왼쪽 위)
    eye_face(d, 250, 340, 130, 'wow' if t > 6.5 else 'smile')
    # 귤 그릇: 귤이 하나씩 쌓임(0.8초~5.3초)
    kk = int(max(0, min(len(SLOTS), (t-0.8)/0.75+1)))
    for j in range(kk):
        dx, dy = SLOTS[j]
        pop = ease((t-0.8-j*0.75)/0.35)
        tangerine(d, BOWL_X+dx, BOWL_Y+dy+(1-pop)*-40, 40)
    d.chord([BOWL_X-150, BOWL_Y-60, BOWL_X+150, BOWL_Y+120], 0, 180, fill=BOWL)
    d.line([BOWL_X-150, BOWL_Y+30, BOWL_X+150, BOWL_Y+30], fill=BOWL_D, width=6)
    # 아래: 아이 손(왼쪽, 점점 노랑)과 아빠 손(오른쪽, 그대로)
    k = ease((t-2.0)/5.0)
    draw_hand(im, 280, 890, 0.8, mix(SKIN, PALM_Y, k))
    draw_hand(im, 790, 870, 0.95, SKIN)
    lab(im, '귤 냠냠', (810, 190), LY, t, 1.2, 6.2)
    lab(im, '노랑!', (280, 600), LT, t, 6.0)
    lab(im, '아빠 손', (790, 585), LM, t, 7.4)
    lab(im, '눈: 하얀색', (525, 355), LM, t, 9.0)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/tangerine_palms_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('tangerine_palms', s1, S1, s2, S2, out,
              preview=[(s1, int(3.0*F), S1), (s2, int(3.0*F), S2), (s2, int(7.0*F), S2), (s2, int(13.5*F), S2)])
