"""추우니까 코에서 물이 줄줄 나와! 나 감기야?(12/23): 상황(겨울 하원길, 아이 코끝에 맑은 콧물 한 방울)
→ 답(나란히: 왼쪽 차가운 창문에 '하~' 하면 김이 서리고 물방울이 맺혀 흘러내림 / 오른쪽 차가운 코끝에서 내쉰 숨이 같은 박자로 물방울이 됨).
사용: python3 example_cold_runny_nose_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, HAIR, FBW, LT, LM, LG, MOUTH

WARM = (248, 196, 164); DROP = (186, 214, 244); DROP_HI = (236, 244, 252)
COAT = (236, 170, 160); COAT_D = (214, 146, 140); HAT = (160, 190, 170); HAT_D = (140, 176, 150)
SCARF = (246, 214, 140); SCARF_D = (232, 196, 120)
SKY_T = (206, 218, 240); SKY_B = (240, 238, 246); WALK = (224, 220, 230); WALK_L = (234, 230, 238)
GLASS = (206, 224, 242); FRAME = (250, 250, 252); FOG = (246, 248, 252); NOSE_SH = (240, 208, 180)


def composite(im, layer):
    return Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')


def blob(ld, x, y, r, col, a):
    ld.ellipse([x-r, y-r, x+r, y+r], fill=col+(int(255*max(0, min(1, a))),))


def drop(d, x, y, r):
    """맑은 물방울(위가 뾰족한 눈물 모양)."""
    d.polygon([(x, y-r*1.9), (x-r*0.86, y-r*0.35), (x+r*0.86, y-r*0.35)], fill=DROP)
    d.ellipse([x-r, y-r, x+r, y+r], fill=DROP)
    d.ellipse([x-r*0.45, y-r*0.5, x-r*0.05, y-r*0.05], fill=DROP_HI)


def snow(d, t, seed, x0, x1, y0, y1, n=14):
    for k in range(n):
        x = x0+((k*137+seed*31) % (x1-x0)) + 10*math.sin(t*0.8+k)
        y = y0+((k*89+seed*17)+t*30) % (y1-y0)
        d.ellipse([x-6, y-6, x+6, y+6], fill=(255, 255, 255))


# ---------------- 장면 1: 겨울 하원길 ----------------
S1 = int(4.0*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), SKY_B); d = ImageDraw.Draw(im)
    for y in range(0, 700):
        d.line([0, y, W, y], fill=mix(SKY_T, SKY_B, y/700))
    d.rounded_rectangle([80, 400, 380, 700], radius=24, fill=(246, 224, 200))
    d.polygon([(60, 410), (230, 300), (400, 410)], fill=(232, 176, 150))
    for x in (125, 265):
        d.rounded_rectangle([x, 470, x+70, 540], radius=12, fill=(214, 232, 244))
    d.rectangle([880, 420, 900, 700], fill=(186, 160, 140))
    for a, l in ((-0.7, 110), (0.6, 120), (-0.3, 90), (0.9, 80)):
        d.line([890, 520, 890+math.sin(a)*l, 520-math.cos(a)*l], fill=(186, 160, 140), width=10)
    d.rectangle([0, 700, W, H], fill=WALK)
    for x in range(0, W, 180): d.line([x, 700, x-80, H], fill=WALK_L, width=6)
    snow(d, t, 1, 0, W, 140, 700)
    d.text((W/2, 80), '코에서 물이 줄줄!', font=FBW, fill=TXT, anchor='mm')
    cx, cy, r = 560, 500, 130
    d.rounded_rectangle([cx-170, 640, cx+170, 1000], radius=110, fill=COAT)
    d.line([cx, 700, cx, 1000], fill=COAT_D, width=8)
    face(d, cx, cy, r, 0, mood='smile')
    # 코(작은 동그라미) + 빨간 볼
    d.ellipse([cx-16, cy+r*0.18, cx+16, cy+r*0.18+26], fill=NOSE_SH)
    # 털모자
    d.chord([cx-140, 350, cx+140, 560], 180, 360, fill=HAT)
    d.ellipse([cx-30, 330, cx+30, 390], fill=(246, 246, 250))
    d.rectangle([cx-142, 445, cx+142, 470], fill=HAT_D)
    # 목도리
    d.rounded_rectangle([cx-150, 615, cx+150, 680], radius=32, fill=SCARF)
    d.rounded_rectangle([cx+50, 640, cx+110, 790], radius=24, fill=SCARF_D)
    # 입김(작게, 위로 퍼짐)
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    for k in range(10):
        u = t-0.3-k*0.25
        if u < 0 or u > 1.6: continue
        blob(ld, cx+70+60*u, cy+r*0.55-30*u, 16+14*u, (255, 255, 255), 0.6*(1-u/1.6))
    im = composite(im, layer); d = ImageDraw.Draw(im)
    # 콧물 한 방울: 1.2초부터 콧구멍 아래로 천천히 내려옴(입 위에서 멈춤)
    k = ease((t-1.2)/1.6)
    if t > 1.2:
        drop(d, cx-10, cy+r*0.18+28+6*k, 5+4*k)
    return im


# ---------------- 장면 2: 나란히 — 창문 / 코끝 ----------------
S2 = int(13.0*F)
BREATHS = (1.0, 3.6, 6.2)   # 두 쪽이 같은 박자로 숨을 내쉼
WIN = (290, 360, 500, 840)   # 왼쪽 창문
NX, NY = 830, 600            # 오른쪽 코끝 위치


def breath_amt(t):
    """지금까지 내쉰 숨의 양(0~3)."""
    return sum(ease((t-b-0.4)/1.4) for b in BREATHS)


def breathing(t):
    return any(0 <= t-b <= 1.6 for b in BREATHS)


def small_side(d, cx, cy, r, open_mouth):
    """오른쪽을 보는 작은 옆얼굴(왼쪽 칸)."""
    d.rounded_rectangle([cx-r*0.95, cy+r*0.75, cx+r*0.75, cy+r*2.2], radius=int(r*0.6), fill=COAT)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN)
    d.chord([cx-r-2, cy-r-4, cx+r+2, cy+r*0.2], 180, 360, fill=HAT)
    d.pieslice([cx-r-2, cy-r, cx+r*0.2, cy+r*0.9], 90, 270, fill=HAT)
    d.ellipse([cx+r*0.92-12, cy+r*0.02-12, cx+r*0.92+12, cy+r*0.02+18], fill=SKIN)
    d.ellipse([cx+r*0.48-8, cy-r*0.22-9, cx+r*0.48+8, cy-r*0.22+9], fill=INK)
    d.ellipse([cx+r*0.30-20, cy+r*0.28-11, cx+r*0.30+20, cy+r*0.28+11], fill=(250, 206, 196))
    d.rounded_rectangle([cx-r*0.9, cy+r*0.72, cx+r*0.7, cy+r*1.05], radius=int(r*0.16), fill=SCARF)
    mx, my = cx+r*0.86, cy+r*0.48
    if open_mouth:
        d.ellipse([mx-18, my-14, mx+12, my+20], fill=MOUTH)
    else:
        d.arc([mx-22, my-10, mx+6, my+10], 300, 60, fill=LIP, width=5)
    return mx+10, my


def big_side(d, cx, cy, r):
    """오른쪽을 보는 큰 옆얼굴(오른쪽 칸). 코가 또렷."""
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN)
    d.chord([cx-r-2, cy-r-4, cx+r+2, cy+r*0.1], 180, 360, fill=HAT)
    d.pieslice([cx-r-2, cy-r, cx+r*0.1, cy+r*0.95], 90, 270, fill=HAT)
    d.rectangle([cx-r-2, cy-r*0.12, cx+r*0.1, cy+r*0.08], fill=HAT_D)
    # 코: 얼굴 오른쪽 끝에 둥글게 튀어나옴
    nx, ny = cx+r*0.95, cy+r*0.02
    d.ellipse([nx-34, ny-30, nx+34, ny+40], fill=SKIN)
    d.ellipse([nx-12, ny+20, nx+8, ny+34], fill=NOSE_SH)   # 콧구멍 자리(살짝 그늘)
    d.ellipse([cx+r*0.45-13, cy-r*0.25-15, cx+r*0.45+13, cy-r*0.25+15], fill=INK)
    d.ellipse([cx+r*0.25-34, cy+r*0.25-18, cx+r*0.25+34, cy+r*0.25+18], fill=(250, 206, 196))
    d.arc([cx+r*0.55, cy+r*0.40, cx+r*0.85, cy+r*0.62], 300, 70, fill=LIP, width=7)
    d.rounded_rectangle([cx-r*0.95, cy+r*0.78, cx+r*0.75, cy+r*1.25], radius=int(r*0.2), fill=SCARF)
    return nx, ny+30


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '창문이랑 코끝', font=FBW, fill=TXT, anchor='mm')
    d.line([W/2, 200, W/2, 1000], fill=(222, 218, 232), width=4)
    amt = breath_amt(t); br = breathing(t)
    # ---- 왼쪽: 창문 ----
    x0, y0, x1, y1 = WIN
    d.rounded_rectangle([x0-18, y0-18, x1+18, y1+18], radius=16, fill=FRAME)
    d.rectangle([x0, y0, x1, y1], fill=GLASS)
    snow(d, t, 2, x0+10, x1-10, y0+10, y1-10, n=7)
    mx, my = small_side(d, 150, 620, 80, br)
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    fy = my
    # 김 서림: 숨이 닿은 자리에 뿌옇게
    fog_a = min(0.85, 0.35*amt) * (1 if t < 12 else 1)
    if fog_a > 0:
        rr = 40+25*min(amt, 3)
        ld.ellipse([x0+4, fy-rr, x0+4+rr*1.5, fy+rr], fill=FOG+(int(255*fog_a),))
    # 입김 알갱이: 입 → 창문
    for b in BREATHS:
        for k in range(10):
            u = t-b-k*0.12
            if u < 0 or u > 1.0: continue
            x = mx+(x0+10-mx)*ease(u/0.8)
            y = my+((k*37) % 7-3)*6*u
            blob(ld, x, y, 14+10*u, WARM, 0.55*(1-u))
    # ---- 오른쪽: 코끝 ----
    im = composite(im, layer); d = ImageDraw.Draw(im)
    snow(d, t, 3, 560, W-30, 220, 1000, n=8)
    nx, ny = big_side(d, 690, 560, 150)
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    for b in BREATHS:
        for k in range(10):
            u = t-b-k*0.12
            if u < 0 or u > 1.0: continue
            x = nx+5+120*ease(u/0.9)
            y = ny+10+40*u+((k*37) % 7-3)*5*u
            blob(ld, x, y, 12+10*u, WARM, 0.55*(1-u))
    im = composite(im, layer); d = ImageDraw.Draw(im)
    # ---- 물방울: 두 쪽이 같은 박자로 ----
    # 창문: 김 위에 작은 물방울이 맺히고, 세 번째 숨 뒤 한 방울이 주르륵
    beads = [(x0+30, fy-20), (x0+60, fy+15), (x0+44, fy+40), (x0+85, fy-5), (x0+20, fy+20)]
    for j, (bx, by) in enumerate(beads):
        g = min(1, max(0, amt-0.6-j*0.35))
        if g > 0: drop(d, bx, by, 5+5*g)
    slide = ease((t-7.6)/2.4)
    if t > 7.6:
        drop(d, x0+44, fy+40+170*slide, 11)
        d.line([x0+44, fy+50, x0+44, fy+40+170*slide-12], fill=DROP, width=6)
    # 코끝: 콧구멍 아래 같은 박자로 커지는 한 방울, 세 번째 숨 뒤 살짝 내려옴
    g = min(1, max(0, (amt-0.6)/2.0))
    if g > 0:
        drop(d, nx, ny+14+12*g+36*slide, 5+9*g)
    lab(im, '차가운 창문', ((x0+x1)/2, 260), LM, t, 0.4)
    lab(im, '차가운 코끝', (790, 260), LM, t, 0.4)
    lab(im, '물방울', (W/2, 920), LT, t, 4.8)
    lab(im, '똑같아!', (W/2, 170+0), LG, t, 9.0)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/cold_runny_nose_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('runnynose', s1, S1, s2, S2, out,
              preview=[(s1, int(3.0*F), S1), (s2, int(2.0*F), S2), (s2, int(6.0*F), S2), (s2, int(12.5*F), S2)])
