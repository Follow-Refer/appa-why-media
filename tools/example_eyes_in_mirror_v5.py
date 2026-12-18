"""거울 속 내 눈은 안 움직여!(12/19): 상황(욕실 거울 앞, 거울 속 아빠 눈은 휙휙, 내 눈은 가만히)
→ 답(아빠가 본 내 눈은 휙 움직임 / 머리가 찍은 사진 세 장 중 흐릿한 한 장이 쏙 빠지고 또렷한 두 장만 남음).
사용: python3 example_eyes_in_mirror_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from PIL import ImageFilter
from example_yawn_catch_v5 import lab, FBW, LT, LM, LG, HAIR
from example_mirror_hand_v5 import bathroom, mirror, TILE, GLASS, GLASS_L, KID_SHIRT, DAD_SHIRT, FRAME_D

CHEEK = (250, 206, 196)


def face(d, cx, cy, r, gaze=0.0, mood='smile', ears=True):
    """정면 얼굴, 흰자 있는 눈. gaze -1(화면 왼쪽)~+1(오른쪽)."""
    if ears:
        for sx in (-1, 1):
            d.ellipse([cx+sx*r*0.98-r*0.15, cy-r*0.08, cx+sx*r*0.98+r*0.15, cy+r*0.26], fill=SKIN)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN)
    d.chord([cx-r-2, cy-r-6, cx+r+2, cy+r*0.16], 180, 360, fill=HAIR)
    ey = cy+r*0.10
    for sx in (-1, 1):
        ex = cx+sx*r*0.38; w = r*0.25; h = r*0.19
        d.ellipse([ex-w, ey-h, ex+w, ey+h], fill=(255, 255, 255), outline=(206, 180, 164), width=max(2, int(r*0.02)))
        p = r*0.115; px = ex+gaze*(w-p*1.05)
        d.ellipse([px-p, ey-p, px+p, ey+p], fill=INK)
        d.ellipse([px-p*0.5, ey-p*0.6, px, ey-p*0.1], fill=(255, 255, 255))
        d.ellipse([cx+sx*r*0.62-r*0.14, cy+r*0.34, cx+sx*r*0.62+r*0.14, cy+r*0.50], fill=CHEEK)
    my = cy+r*0.54
    if mood == 'wow': d.ellipse([cx-r*0.12, my-r*0.04, cx+r*0.12, my+r*0.20], fill=(200, 110, 118))
    else: d.arc([cx-r*0.24, my-r*0.16, cx+r*0.24, my+r*0.14], 20, 160, fill=LIP, width=max(3, int(r*0.06)))


def back(d, cx, hy, r, shirt):
    """뒷모습: 머리와 어깨."""
    d.rounded_rectangle([cx-r*1.35, hy+r*0.85, cx+r*1.35, H+80], radius=int(r*0.7), fill=shirt)
    for sx in (-1, 1): d.ellipse([cx+sx*r-r*0.14, hy-r*0.08, cx+sx*r+r*0.14, hy+r*0.28], fill=SKIN)
    d.ellipse([cx-r, hy-r, cx+r, hy+r], fill=HAIR)


def swish(t, beats, dur=0.28):
    """beats: [(시각, 목표)] 사이를 휙 옮겨 감."""
    g = -1.0
    for t0, to in beats:
        if t >= t0: g = g+(to-g)*ease((t-t0)/dur)
    return g


# ---------------- 장면 1: 욕실 거울 ----------------
S1 = int(4.2*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), TILE); d = bathroom(im)
    d.text((W/2, 80), '거울 속 내 눈은 안 움직여!', font=FBW, fill=TXT, anchor='mm')
    MB = (130, 160, 950, 720); mirror(d, MB)
    clip = Image.new('L', (W, H), 0); ImageDraw.Draw(clip).rounded_rectangle(MB, radius=28, fill=255)
    layer = im.copy(); dl = ImageDraw.Draw(layer)
    for cx, hy, r, shirt in ((345, 375, 125, DAD_SHIRT), (725, 450, 112, KID_SHIRT)):
        dl.rounded_rectangle([cx-r*1.3, hy+r*0.9, cx+r*1.3, H], radius=int(r*0.6), fill=shirt)
    g = swish(t, [(0.8, 1), (1.6, -1), (2.4, 1), (3.2, -1)])
    face(dl, 345, 375, 125, g)
    face(dl, 725, 450, 112, 0, mood='wow' if t > 1.8 else 'smile')
    im.paste(layer, (0, 0), clip); d = ImageDraw.Draw(im)
    back(d, 345, 855, 130, DAD_SHIRT); back(d, 725, 925, 112, KID_SHIRT)
    return im


# ---------------- 장면 2: 아빠가 본 눈 / 내가 본 눈 ----------------
S2 = int(14.6*F)
PW, PH = 270, 250
def photo(gaze, blur=False):
    """머리가 찍은 사진 한 장(눈 둘레만 크게)."""
    inner = Image.new('RGB', (PW-28, PH-28), (224, 234, 244))
    w, h = inner.size
    if not blur:
        face(ImageDraw.Draw(inner), w/2, h/2+4, 92, gaze)
    else:
        acc = np.zeros((h, w, 3)); K = 15
        for k in range(K):
            f = Image.new('RGB', (w, h), (224, 234, 244))
            u = -1+2*k/(K-1)
            face(ImageDraw.Draw(f), w/2+u*13, h/2+4, 92, u*0.6); acc += np.asarray(f)/K
        inner = Image.fromarray(acc.astype('uint8')).filter(ImageFilter.GaussianBlur(4))
    p = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle([0, 0, PW-1, PH-1], radius=26, fill=(255, 255, 255, 255), outline=FRAME_D+(255,), width=3)
    m = Image.new('L', inner.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w-1, h-1], radius=16, fill=255)
    p.paste(inner, (14, 14), m)
    return p
P_L, P_B, P_R = photo(-1), photo(0, True), photo(1)


def put(im, p, cx, cy, a=1.0, s=1.0):
    if a <= 0: return im
    q = p.resize((max(1, int(PW*s)), max(1, int(PH*s)))) if s != 1 else p.copy()
    q.putalpha(q.getchannel('A').point(lambda v: int(v*a)))
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); layer.paste(q, (int(cx-q.width/2), int(cy-q.height/2)))
    return Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')


T_MOVE = (1.8, 3.8); T_OUT = 6.4; T_JOIN = 7.6; PY = 800
def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '눈이 휙! 할 때', font=FBW, fill=TXT, anchor='mm')
    # 위: 아빠가 본 내 얼굴(천천히 보여 줌)
    d.rounded_rectangle([310, 190, 770, 590], radius=60, fill=SKY)
    g = -1+2*ease((t-T_MOVE[0])/(T_MOVE[1]-T_MOVE[0]))
    if t > 9.6: g = 1-2*ease((t-9.6)/0.35)
    if t > 10.6: g = -1+2*ease((t-10.6)/0.35)
    face(d, 540, 415, 152, g)
    # 아래: 머리가 찍은 사진
    pop = lambda t0: (ease((t-t0)/0.5), 0.85+0.15*ease((t-t0)/0.5))
    j = ease((t-T_JOIN)/1.2)
    a, s = pop(0.8); im = put(im, P_L, 220+170*j, PY, a, s)
    a, s = pop(4.2); im = put(im, P_R, 860-170*j, PY, a, s)
    a, s = pop(2.6); o = ease((t-T_OUT)/1.2)
    im = put(im, P_B, 540, PY+150*o, a*(1-o), s*(1-0.3*o))
    lab(im, '아빠가 본 눈', (540, 190), LG, t, 0.6)
    lab(im, '흐릿', (540, PY-165), LT, t, 4.4, T_OUT+0.1)
    lab(im, '쏙 빼고', (540, PY-165), LT, t, T_OUT+0.5, 8.6)
    lab(im, '내가 본 눈', (540, PY+180), LM, t, 9.0)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/eyes_in_mirror_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('eyesmirror', s1, S1, s2, S2, out,
              preview=[(s1, int(3.0*F), S1), (s2, int(5.4*F), S2), (s2, int(7.2*F), S2), (s2, int(13*F), S2)])
