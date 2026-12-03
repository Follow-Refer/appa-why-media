"""하~ 하면 따뜻한데 후~ 하면 차가워!(12/4): 상황(겨울 하원길, 아이가 손에 입김)
→ 답(옆에서 본 두 줄: 위 '하~'는 느리고 넓은 따뜻한 입김이 그대로 손에 / 아래 '후~'는 빠른 바람이 옆의 찬 공기 알갱이를 줄줄이 끌고 가서 손에 닿을 땐 파랗게).
사용: python3 example_warm_cool_breath_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, HAIR, FBW, LT, LM, LG, MOUTH

WARM = (248, 186, 150); COLD = (170, 200, 238); COAT = (236, 170, 160); COAT_D = (214, 146, 140)
SKY_T = (206, 218, 240); SKY_B = (240, 238, 246); WALK = (224, 220, 230); WALK_L = (234, 230, 238)
SLEEVE = (160, 190, 170)


def blob(layer_d, x, y, r, col, a):
    layer_d.ellipse([x-r, y-r, x+r, y+r], fill=col+(int(255*max(0, min(1, a))),))


def composite(im, layer):
    return Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')


# ---------------- 장면 1: 겨울 하원길 ----------------
S1 = int(4.0*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), SKY_B); d = ImageDraw.Draw(im)
    for y in range(0, 700):
        d.line([0, y, W, y], fill=mix(SKY_T, SKY_B, y/700))
    # 유치원 건물(멀리)
    d.rounded_rectangle([90, 380, 420, 700], radius=24, fill=(246, 224, 200))
    d.polygon([(70, 390), (255, 270), (440, 390)], fill=(232, 176, 150))
    for x in (140, 300):
        d.rounded_rectangle([x, 450, x+70, 520], radius=12, fill=(214, 232, 244))
    # 앙상한 나무
    d.rectangle([880, 420, 900, 700], fill=(186, 160, 140))
    for a, l in ((-0.7, 110), (0.6, 120), (-0.3, 90), (0.9, 80)):
        d.line([890, 520, 890+math.sin(a)*l, 520-math.cos(a)*l], fill=(186, 160, 140), width=10)
    d.rectangle([0, 700, W, H], fill=WALK)
    for x in range(0, W, 180): d.line([x, 700, x-80, H], fill=WALK_L, width=6)
    d.text((W/2, 80), '하~ 따뜻, 후~ 차가워!', font=FBW, fill=TXT, anchor='mm')
    # 아이(앞모습): 패딩 몸통 + 얼굴, 두 손은 입 바로 아래 모음
    cx = 560
    d.rounded_rectangle([cx-170, 640, cx+170, 1000], radius=110, fill=COAT)
    d.line([cx, 660, cx, 1000], fill=COAT_D, width=8)
    blow = 'wow'
    face(d, cx, 500, 130, 0.5 if t < 2.0 else 0, mood=blow)
    # 털모자
    d.chord([cx-140, 350, cx+140, 560], 180, 360, fill=(160, 190, 170))
    d.ellipse([cx-30, 330, cx+30, 390], fill=(246, 246, 250))
    d.rectangle([cx-142, 445, cx+142, 470], fill=(140, 176, 150))
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    mx, my = cx, 570
    if t < 2.0:   # 하~ : 넓고 느린 따뜻한 김
        for k in range(14):
            te = 0.2+k*0.12; u = t-te
            if u < 0: continue
            y = my+50*u; x = mx+((k*37) % 9-4)*12*u
            blob(ld, x, y+20, 22+16*u, WARM, 0.55*(1-u/1.8))
    else:         # 후~ : 가늘고 빠른 바람
        for k in range(30):
            te = 2.0+k*0.06; u = t-te
            if u < 0 or u > 0.5: continue
            y = my+20+340*u; x = mx+((k*29) % 5-2)*3
            frac = min(1, 340*u/160)
            blob(ld, x, y, 10, mix(WARM, COLD, frac), 0.8*(1-u/0.5))
    im = composite(im, layer); d = ImageDraw.Draw(im)
    # 두 손: 턱 아래에서 오므려 입김을 받음(짧게)
    for sx in (-1, 1):
        hx, hy = cx+sx*70, 640
        d.line([cx+sx*150, 780, hx+sx*20, hy+30], fill=COAT_D, width=66)
        d.ellipse([cx+sx*150-33, 780-33, cx+sx*150+33, 780+33], fill=COAT_D)
        d.ellipse([hx-50, hy-40, hx+50, hy+44], fill=SKIN)
        d.arc([hx-50, hy-40, hx+50, hy+44], 200 if sx < 0 else 270, 270 if sx < 0 else 340, fill=(236, 206, 180), width=5)
    return im


# ---------------- 장면 2: 옆에서 본 두 줄 ----------------
S2 = int(13.0*F)
ROWS = (390, 790)          # 위: 하~ / 아래: 후~
HEAD_X = 170; HAND_X = 870


def side_head(d, cx, cy, r, mode):
    """오른쪽을 보는 옆얼굴. mode 'ha' 입 크게 / 'hoo' 입 오므림."""
    d.rounded_rectangle([cx-r*0.95, cy+r*0.75, cx+r*0.75, cy+r*2.0], radius=int(r*0.6), fill=COAT)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN)
    d.chord([cx-r-2, cy-r-4, cx+r+2, cy+r*0.2], 180, 360, fill=(160, 190, 170))   # 털모자
    d.pieslice([cx-r-2, cy-r*1.0, cx+r*0.2, cy+r*0.9], 90, 270, fill=(160, 190, 170))
    d.ellipse([cx-r*0.2-10, cy-r*1.2, cx-r*0.2+30, cy-r*0.8], fill=(246, 246, 250))
    d.ellipse([cx+r*0.92-14, cy+r*0.02-14, cx+r*0.92+14, cy+r*0.02+20], fill=SKIN)   # 코
    d.ellipse([cx+r*0.48-9, cy-r*0.22-10, cx+r*0.48+9, cy-r*0.22+10], fill=INK)        # 눈
    d.ellipse([cx+r*0.30-22, cy+r*0.28-12, cx+r*0.30+22, cy+r*0.28+12], fill=(250, 206, 196))
    mx, my = cx+r*0.86, cy+r*0.48
    if mode == 'ha':
        d.ellipse([mx-22, my-18, mx+16, my+26], fill=MOUTH)
    else:
        d.ellipse([mx-6, my-14, mx+22, my+14], fill=LIP)
        d.ellipse([mx+4, my-6, mx+16, my+6], fill=MOUTH)
    return mx+10, my


def hand(d, cx, cy):
    """오른쪽에서 들어온 손(손바닥이 입 쪽). 소매는 화면 밖으로."""
    d.rounded_rectangle([cx+40, cy-46, W+40, cy+46], radius=40, fill=SLEEVE)
    d.rounded_rectangle([cx-24, cy-80, cx+56, cy+70], radius=36, fill=SKIN)
    for k in range(4):
        fy = cy-70+k*34
        d.rounded_rectangle([cx-50, fy-14, cx+10, fy+14], radius=14, fill=SKIN)
    d.rounded_rectangle([cx-10, cy+40, cx+40, cy+96], radius=22, fill=SKIN)


AMB = []
for j in range(46):
    x0 = 330+(j*137) % 470
    side = -1 if j % 2 else 1
    y0 = side*(70+(j*53) % 90)
    AMB.append((x0, y0, 5.0+(j*0.13) + ((j*7) % 5)*0.05))


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '후~ 하면 누가 따라올까?', font=FBW, fill=TXT, anchor='mm')
    d.line([60, 590, W-60, 590], fill=(222, 218, 232), width=4)
    FBIG = FBW
    heads = []
    for r_i, ry in enumerate(ROWS):
        heads.append(side_head(d, HEAD_X, ry-20, 95, 'ha' if r_i == 0 else 'hoo'))
        hand(d, HAND_X, ry)
    d.text((HEAD_X, ROWS[0]-175), '하~', font=FBIG, fill=TXT, anchor='mm')
    d.text((HEAD_X, ROWS[1]-175), '후~', font=FBIG, fill=TXT, anchor='mm')
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    stop = HAND_X-60
    # 찬 공기 알갱이: 두 줄 모두 주변에 가만히(위 줄은 살짝 흔들림만)
    for j, (x0, y0, sj) in enumerate(AMB):
        if j % 3 == 0:   # 위 줄
            y = ROWS[0]+y0*0.95 + 4*math.sin(t*1.3+j)
            blob(ld, x0, y, 11, COLD, 0.85)
        # 아래 줄: sj부터 바람 쪽으로 끌려가 손으로
        ry = ROWS[1]-20+0.48*95
        u = t-sj
        if u < 0:
            x, y, a = x0, ry+y0 + 4*math.sin(t*1.3+j), 0.85
        else:
            k = ease(u/1.0)
            y = ry+y0 + (y0*-0.85)*k
            x = x0 + 60*u*u if u < 1.0 else x0+60+460*(u-1.0)
            a = 0.85 if x < stop-30 else max(0, 0.85*(1-(x-stop+30)/60))
            if x > stop+40: continue
        blob(ld, x, y, 11, COLD, a)
    # 위: 하~ 넓고 느린 따뜻한 입김 (0.8초부터)
    mx, my = heads[0]
    for k in range(80):
        te = 0.8+k*0.13; u = t-te
        if u < 0: continue
        x = mx+150*u
        if x > stop+20: continue
        spread = 0.25+min(1, (x-mx)/600)
        h = (math.sin(k*78.233)*43758.5453) % 1.0-0.5
        y = my+h*2*55*spread
        a = 0.5 if x < stop-40 else 0.5*(1-(x-stop+40)/60)
        blob(ld, x, y, 20+20*spread, WARM, a)
    # 아래: 후~ 가늘고 빠른 바람 (4.3초부터) — 손에 갈수록 파래짐
    mx, my = heads[1]
    for k in range(400):
        te = 4.3+k*0.025; u = t-te
        if u < 0: continue
        x = mx+460*u
        if x > stop+20: continue
        frac = min(1, (x-mx)/(stop-mx))
        cf = min(1, max(0, (t-5.2)/2.5))*frac**0.8
        h = (math.sin(k*12.9898)*43758.5453) % 1.0-0.5
        y = my+h*(6+40*frac)
        a = 0.75 if x < stop-40 else 0.75*(1-(x-stop+40)/60)
        blob(ld, x, y, 9+5*frac, mix(WARM, COLD, cf), a)
    im = composite(im, layer)
    lab(im, '따뜻', (HAND_X-150, ROWS[0]-130), LT, t, 4.8)
    lab(im, '찬 공기 쏙', (560, ROWS[1]+150), LM, t, 6.2)
    lab(im, '시원', (HAND_X-150, ROWS[1]-130), LM, t, 8.4)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/warm_cool_breath_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('breath', s1, S1, s2, S2, out,
              preview=[(s1, int(1.2*F), S1), (s1, int(3.0*F), S1), (s2, int(5.5*F), S2), (s2, int(12.0*F), S2)])
