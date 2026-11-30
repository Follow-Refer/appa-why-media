"""숟가락 속에 내가 거꾸로 있어!(12/1): 상황(차 뒷자리, 숟가락 속 거꾸로 얼굴) → 답(거울 속 손은 같은 쪽, 숟가락 안쪽 손은 반대쪽+거꾸로, 뒤집으면 똑바로).
사용: python3 example_spoon_flip_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, HAIR
from example_mirror_hand_v5 import kid_back, front_person, mirror, KID_SHIRT, LT, LM, FBW, FHD

SEAT = (200, 196, 214); SEAT_D = (176, 172, 194); CAR = (226, 222, 236)
WIN = (214, 232, 244); WIN_L = (236, 244, 250)
SPOON = (206, 214, 228); SPOON_D = (176, 186, 206); SPOON_L = (240, 244, 250)
BACK = (222, 228, 238); LG = (130, 176, 146)


def spoon_face(w, h, k, mode, s):
    """숟가락 머리(타원) 그림. mode: 'in'(거꾸로, 손 반대쪽) / 'back'(똑바로, 작게)."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fill = SPOON if mode == 'in' else BACK
    d.ellipse([0, 0, w-1, h-1], fill=fill, outline=SPOON_D, width=8)
    inner = Image.new('RGB', (w, h), fill); di = ImageDraw.Draw(inner)
    if mode == 'in':
        # 같은 사람(손 = 화면 오른쪽)을 그린 뒤 반 바퀴 돌림 → 위아래·좌우 모두 바뀜
        front_person(di, w/2, h*0.80, s, k, +1, KID_SHIRT, mood='wow')
        inner = inner.rotate(180)
        di = ImageDraw.Draw(inner)
        di.arc([w*0.12, h*0.08, w*0.88, h*0.92], 200, 250, fill=SPOON_L, width=10)
    else:
        front_person(di, w/2, h*0.74, s*0.78, k, +1, KID_SHIRT)
        di.arc([w*0.10, h*0.06, w*0.90, h*0.94], 120, 170, fill=SPOON_L, width=12)
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).ellipse([10, 10, w-11, h-11], fill=255)
    im.paste(inner, (0, 0), m)
    return im


def paste_scaled(im, sp, cx, cy, sx):
    w, h = sp.size; nw = max(2, int(w*sx))
    sp2 = sp.resize((nw, h))
    im.paste(sp2, (int(cx-nw/2), int(cy-h/2)), sp2)


# ---------------- 장면 1: 차 뒷자리 ----------------
S1 = int(4.2*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), CAR); d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 170, 1020, 560], radius=60, fill=WIN)
    for k2 in range(3):   # 창밖 나무가 천천히 지나감
        x = (1100 - (t*120 + k2*380)) % 1300 - 120
        d.ellipse([x-60, 380, x+60, 500], fill=(180, 214, 186)); d.rectangle([x-8, 490, x+8, 560], fill=(186, 160, 140))
    d.line([120, 260, 220, 190], fill=WIN_L, width=16)
    d.rounded_rectangle([140, 520, 940, 1120], radius=120, fill=SEAT)
    d.rounded_rectangle([200, 580, 880, 1120], radius=100, fill=SEAT_D)
    d.text((W/2, 80), '숟가락 속에 내가 거꾸로!', font=FBW, fill=TXT, anchor='mm')
    # 아이(앞모습)
    cx, by = 400, 1060
    d.rounded_rectangle([cx-110, by-250, cx+110, by+40], radius=80, fill=KID_SHIRT)
    face(d, cx, by-250-90+20, 100, 0, mood='wow' if t > 1.6 else 'smile')
    # 숟가락 든 손(몸 옆 짧은 팔)
    hx, hy = cx+150, by-150
    d.line([cx+90, by-200, hx, hy], fill=KID_SHIRT, width=40)
    # 손잡이: 손에서 위로 짧게
    bx, byy = 690, 600
    d.line([hx, hy, bx-10, byy+150], fill=SPOON_D, width=26)
    d.ellipse([hx-26, hy-26, hx+26, hy+26], fill=SKIN)
    sp = spoon_face(230, 300, 0, 'in', 0.42)
    im.paste(sp, (bx-115, byy-150), sp)
    lab(im, '거꾸로?', (bx+120, byy-190), LT, t, 1.8)
    return im


# ---------------- 장면 2: 거울 vs 숟가락 ----------------
S2 = int(14.4*F)
PX = (270, 810)
SB = (810, 430)          # 숟가락 머리 가운데
SPW, SPH = 400, 500
def wave(t):
    k = ease((t-1.0)/2.0)
    if t > 3.0: k = 0.85 + 0.15*math.sin((t-3.0)*5)
    return k

def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), CAR); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '손은 어느 쪽에 있을까?', font=FBW, fill=TXT, anchor='mm')
    k = wave(t)
    d.text((PX[0], 150), '거울', font=FHD, fill=TXT, anchor='mm')
    d.text((PX[1], 150), '숟가락', font=FHD, fill=TXT, anchor='mm')
    d.line([540, 180, 540, 1040], fill=SEAT, width=6)
    # 왼쪽: 거울
    MB = (60, 210, 480, 680); mirror(d, MB)
    mclip = Image.new('L', (W, H), 0); ImageDraw.Draw(mclip).rounded_rectangle(MB, radius=28, fill=255)
    layer = im.copy(); dl = ImageDraw.Draw(layer)
    mhx, mhy = front_person(dl, PX[0]+24.8, 680, 0.62, k, +1, KID_SHIRT)
    im.paste(layer, (0, 0), mclip); d = ImageDraw.Draw(im)
    # 오른쪽: 숟가락. 9.0초부터 뒤집기(1.6초)
    u = (t-9.0)/1.6
    d.rounded_rectangle([SB[0]-18, SB[1]+SPH/2-20, SB[0]+18, SB[1]+SPH/2+70], radius=16, fill=SPOON_D)  # 손잡이 짧게
    if u <= 0:
        sp = spoon_face(SPW, SPH, k, 'in', 0.62); sx = 1
    else:
        uu = ease(min(1, u)); sx = abs(math.cos(math.pi*uu))
        sp = spoon_face(SPW, SPH, k, 'in' if uu < 0.5 else 'back', 0.62)
    paste_scaled(im, sp, SB[0], SB[1], max(0.03, sx))
    d = ImageDraw.Draw(im)
    kid_back(d, PX[0], 1070, 0.8, k)
    kid_back(d, PX[1], 1070, 0.8, k)
    lab(im, '같은 쪽', (PX[0]+120, 250), LM, t, 3.6)
    lab(im, '반대쪽', (PX[1]-110, 640), LT, t, 5.2, 8.8)
    lab(im, '똑바로', (PX[1], 250), LG, t, 10.8)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/spoon_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('spoon', s1, S1, s2, S2, out,
              preview=[(s1, int(3.4*F), S1), (s2, int(6.5*F), S2), (s2, int(9.8*F), S2), (s2, int(14.0*F), S2)])
