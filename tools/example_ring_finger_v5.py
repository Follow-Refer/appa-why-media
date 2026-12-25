"""넷째 손가락만 안 올라가!(12/26): 상황(잠자리 그림책 위, 가운데 접고 넷째가 꼼짝 → 아이 깜짝)
→ 답(엄지·둘째·새끼는 번쩍, 넷째는 꼼짝 → 손등 줄이 보이고, 가운데·넷째 줄이 띠로 묶여 있음, 둘째·새끼는 자기 줄이 하나 더).
사용: python3 example_ring_finger_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import lab, face, LT, LM, LG, KID_SHIRT, BOOK, BOOK_D, BLANKET, BLANKET_D

SKIN_D = (226, 196, 170); TEND = (232, 186, 160); BAND = (240, 140, 100); SHADOW = (200, 170, 120)
# 손가락: (이름, 밑동 x 오프셋, 길이, 폭)
FING = [('index', -150, 225, 80), ('middle', -52, 250, 84), ('ring', 44, 232, 80), ('little', 132, 178, 70)]


def hand(im, cx, by, s, lift, fold_mid=True, tend=0.0, band=0.0, extra=0.0, wig=0.0):
    """위에서 본 오른손(손바닥이 아래). cx: 손 가운데, by: 손바닥 위 가장자리 y. lift: dict 손가락→0~1."""
    d = ImageDraw.Draw(im)
    # 소매·손목
    d.rounded_rectangle([cx-120*s, by+300*s, cx+120*s, H+40], radius=int(40*s), fill=SKIN)
    d.rounded_rectangle([cx-150*s, by+420*s, cx+150*s, H+80], radius=int(50*s), fill=KID_SHIRT)
    # 엄지(왼쪽 아래로 비스듬히)
    tl = lift.get('thumb', 0)
    tx, ty = cx-190*s, by+150*s-30*s*tl
    if tl > 0:
        d.line([cx-120*s+16*s*tl, by+250*s+16*s*tl, tx-40*s+16*s*tl, ty+16*s*tl], fill=SHADOW, width=int(76*s))
    d.line([cx-120*s, by+250*s, tx-40*s, ty], fill=SKIN, width=int(76*s))
    d.ellipse([tx-40*s-38*s, ty-38*s, tx-40*s+38*s, ty+38*s], fill=SKIN)
    # 손가락
    for nm, ox, L, w in FING:
        x = cx+ox*s; w = w*s
        if nm == 'middle' and fold_mid:
            d.rounded_rectangle([x-w/2, by-26*s, x+w/2, by+40*s], radius=int(w/2), fill=SKIN)
            d.arc([x-w/2+10*s, by-20*s, x+w/2-10*s, by+30*s], 200, 340, fill=SKIN_D, width=max(3, int(5*s)))
            continue
        lv = lift.get(nm, 0); dx = 0
        if nm == 'ring': dx = wig*6*s*math.sin(wig*40)
        up = 26*s*lv; grow = 1+0.07*lv
        if lv > 0:
            sh = 18*s*lv
            d.rounded_rectangle([x-w/2+sh, by-L*s+sh, x+w/2+sh, by+30*s+sh], radius=int(w/2), fill=SHADOW)
        ww = w*grow
        d.rounded_rectangle([x-ww/2+dx, by-L*s*grow-up, x+ww/2+dx, by+30*s], radius=int(ww/2), fill=SKIN)
        # 손톱
        nw = ww*0.56
        d.rounded_rectangle([x-nw/2+dx, by-L*s*grow-up+12*s, x+nw/2+dx, by-L*s*grow-up+12*s+nw*1.1], radius=int(nw/2), fill=(252, 236, 222))
    # 손바닥(손등)
    d.rounded_rectangle([cx-205*s, by, cx+185*s, by+330*s], radius=int(110*s), fill=SKIN)
    # 손등 줄
    if tend > 0:
        col = mix(SKIN, TEND, tend)
        for nm, ox, L, w in FING:
            x0 = cx+ox*s*0.35; y0 = by+330*s; x1 = cx+ox*s; y1 = by+30*s
            d.line([x0, y0, x1, y1], fill=col, width=int(13*s))
        # 둘째·새끼 자기 줄
        if extra > 0:
            ec = mix(SKIN, LM, extra)
            for nm, ox, sx_ in (('index', -150, 1), ('little', 132, -1)):
                x0 = cx+ox*s*0.35+sx_*26*s; x1 = cx+ox*s+sx_*24*s
                d.line([x0, by+330*s, x1, by+40*s], fill=ec, width=int(11*s))
        # 가운데·넷째 사이 띠
        if band > 0:
            def at(ox, f):
                x0 = cx+ox*s*0.35; x1 = cx+ox*s; return x0+(x1-x0)*f, by+330*s+(30*s-330*s)*f
            for (f1, f2) in ((0.62, 0.74), (0.72, 0.84)):
                p1 = at(-52, f1); p2 = at(44, f2)
                d.line([p1, p2], fill=mix(SKIN, BAND, band), width=int(15*s))
    return d


# ---------------- 장면 1: 잠자리, 그림책 위 손 → 넷째가 꼼짝 ----------------
S1 = int(3.5*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BLANKET); d = ImageDraw.Draw(im)
    for y in range(0, H, 90): d.line([0, y, W, y+40], fill=BLANKET_D, width=10)
    d.rounded_rectangle([200, 380, 980, 1120], radius=30, fill=BOOK_D)
    d.rounded_rectangle([220, 360, 1000, 1100], radius=30, fill=BOOK)
    face(d, 210, 220, 120, 0, 'wow' if t > 1.6 else 'smile')
    wig = 1 if 0.8 < t < 3.2 else 0
    hand(im, 620, 640, 0.95, {'ring': 0.10*wig*(0.5+0.5*math.sin(t*14))}, wig=wig*t)
    return im


# ---------------- 장면 2: 하나씩 번쩍 → 넷째 꼼짝 → 줄이 묶여 있음 ----------------
S2 = int(14.5*F); CX, BY, SC = 560, 560, 1.15
def bump(t, t0, up=0.6, hold=1.4, down=0.6):
    return ease((t-t0)/up)*(1-ease((t-t0-up-hold)/down))
def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BOOK); d = ImageDraw.Draw(im)
    lift = {'thumb': bump(t, 0.6, hold=0.8), 'index': bump(t, 2.0, hold=1.2), 'little': bump(t, 3.8, hold=1.0)}
    trying = (t > 5.6)
    rl = 0.10*(0.5+0.5*math.sin(t*12)) if 5.6 < t < 9.0 else 0
    lift['ring'] = rl
    tend = ease((t-8.0)/1.0); band = ease((t-8.8)/0.8)*(0.75+0.25*math.sin(t*5)); extra = ease((t-10.6)/0.8)
    hand(im, CX, BY, SC, lift, tend=tend, band=band, extra=extra, wig=(t if 5.6 < t < 9.0 else 0))
    d = ImageDraw.Draw(im)
    # 넷째 손끝 위 작은 반짝(애쓰는 중)
    if 5.6 < t < 9.0:
        x = CX+44*SC; y = BY-232*SC-40
        for a in (-50, -90, -130):
            ra = math.radians(a); r0 = 18; r1 = 40
            d.line([x+r0*math.cos(ra), y+r0*math.sin(ra), x+r1*math.cos(ra), y+r1*math.sin(ra)], fill=LT, width=7)
    lab(im, '번쩍!', (CX-150*SC, BY-225*SC-120), LG, t, 2.4, 5.2)
    lab(im, '꼼짝!', (CX+44*SC+40, BY-232*SC-130), LT, t, 6.2)
    lab(im, '줄이 묶였어', (900, BY+170*SC), LT, t, 9.2)
    lab(im, '줄 하나 더', (190, BY+300*SC), LM, t, 11.0)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/ring_finger_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('ringfinger', s1, S1, s2, S2, out,
              preview=[(s1, int(2.5*F), S1), (s2, int(3.0*F), S2), (s2, int(7.0*F), S2), (s2, int(10.0*F), S2), (s2, int(13.5*F), S2)][1:])
