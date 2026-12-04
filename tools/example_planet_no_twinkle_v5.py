"""아빠, 저 별은 반짝반짝 안 해!(12/5): 상황(겨울 저녁 하원길, 별들은 반짝반짝, 토성 하나만 가만히)
→ 답(별빛 한 줄기 vs 토성 빛 여러 줄기가 일렁이는 공기를 지나 아이 눈에 닿음. 한 줄기는 휘청휘청 반짝, 여러 줄기는 서로 메워 그대로).
사용: python3 example_planet_no_twinkle_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, FBW, LT, LM, LG

NIGHT_T = (72, 80, 128); NIGHT_B = (128, 124, 170)
STAR = (250, 246, 220); SAT = (246, 214, 140); SAT_R = (226, 196, 140)
COAT = (236, 170, 160); COAT_D = (214, 146, 140); HAT = (160, 190, 170)
AIR = (196, 214, 244)


def sky(d, top, bot, y0=0, y1=H):
    for y in range(y0, y1):
        d.line([0, y, W, y], fill=mix(top, bot, (y-y0)/max(1, y1-y0)))


def sparkle(d, x, y, r, col, a=1.0):
    """반짝 별 모양(십자 + 점). r이 클수록 반짝."""
    if r <= 0.5: return
    c = mix((90, 96, 140), col, max(0, min(1, a)))
    d.polygon([(x, y-r*2.2), (x+r*0.35, y-r*0.35), (x+r*2.2, y), (x+r*0.35, y+r*0.35),
               (x, y+r*2.2), (x-r*0.35, y+r*0.35), (x-r*2.2, y), (x-r*0.35, y-r*0.35)], fill=c)
    d.ellipse([x-r*0.7, y-r*0.7, x+r*0.7, y+r*0.7], fill=c)


def twk(t, seed):
    """0~1 사이로 빠르게 출렁이는 값(반짝임)."""
    return 0.5+0.25*math.sin(t*9.1+seed)+0.25*math.sin(t*13.7+seed*2.3)


def saturn(d, x, y, r):
    d.ellipse([x-r*2.0, y-r*0.55, x+r*2.0, y+r*0.55], outline=SAT_R, width=max(3, int(r*0.22)))
    d.ellipse([x-r, y-r, x+r, y+r], fill=SAT)
    d.arc([x-r*2.0, y-r*0.55, x+r*2.0, y+r*0.55], 0, 180, fill=SAT_R, width=max(3, int(r*0.22)))


# ---------------- 장면 1: 겨울 저녁 하원길 ----------------
S1 = int(4.4*F)
STARS1 = [(130, 230, 1.0), (300, 170, 2.1), (470, 290, 3.3), (880, 200, 4.4), (960, 360, 5.2), (200, 420, 6.1), (660, 180, 7.0)]
PX, PY = 760, 330   # 토성(맨눈엔 밝은 점)


def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky(d, NIGHT_T, NIGHT_B, 0, 720)
    d.text((W/2, 80), '저 별은 반짝반짝 안 해!', font=FBW, fill=(244, 240, 252), anchor='mm')
    for x, y, s in STARS1:
        k = twk(t, s)
        sparkle(d, x, y, 5+7*k, STAR, 0.45+0.55*k)
    # 토성: 가만히, 살짝 노란 둥근 점
    d.ellipse([PX-30, PY-30, PX+30, PY+30], fill=mix(NIGHT_B, SAT, 0.25))
    d.ellipse([PX-14, PY-14, PX+14, PY+14], fill=SAT)
    if t > 1.6:   # 아이가 알아챈 순간: 토성 둘레에 작은 동그라미 표시
        a = min(1, (t-1.6)/0.6)
        d.ellipse([PX-52, PY-52, PX+52, PY+52], outline=mix(NIGHT_T, (246, 236, 250), a), width=5)
    # 아파트 실루엣 + 길
    for x0, x1, top in ((0, 210, 560), (230, 420, 610), (820, 1080, 540)):
        d.rectangle([x0, top, x1, 720], fill=(96, 98, 140))
        for wy in range(top+30, 700, 60):
            for wx in range(x0+26, x1-30, 56):
                d.rectangle([wx, wy, wx+24, wy+28], fill=(246, 214, 140) if (wx+wy) % 3 else (120, 124, 166))
    d.rectangle([0, 720, W, H], fill=(150, 146, 176))
    for x in range(-40, W, 200): d.line([x, 720, x-90, H], fill=(162, 158, 188), width=6)
    # 아이(앞모습): 위를 올려다봄
    cx = 600
    d.rounded_rectangle([cx-160, 760, cx+160, 1100], radius=110, fill=COAT)
    d.line([cx, 780, cx, 1100], fill=COAT_D, width=8)
    for sx in (-1, 1):
        d.rounded_rectangle([cx+sx*160-36, 800, cx+sx*160+36, 960], radius=34, fill=COAT_D)
        d.ellipse([cx+sx*160-30, 930, cx+sx*160+30, 990], fill=SKIN)
    face(d, cx, 640, 125, 0, mood='wow')
    d.chord([cx-135, 490, cx+135, 690], 180, 360, fill=HAT)
    d.ellipse([cx-28, 470, cx+28, 526], fill=(246, 246, 250))
    d.rectangle([cx-137, 578, cx+137, 604], fill=(140, 176, 150))
    return im


# ---------------- 장면 2: 일렁이는 공기를 지나오는 빛 ----------------
S2 = int(13.0*F)
XS, XP = 300, 780           # 왼쪽: 별 / 오른쪽: 토성
TOP_Y = 250; AIR0, AIR1 = 430, 640; EYE_Y = 860
NB = 7                     # 토성 빛 줄기 수


def bend(y, t, seed, amp):
    """공기층 안에서만 옆으로 휘는 정도(아래로 갈수록 누적)."""
    if y < AIR0: return 0.0
    u = min(1, (y-AIR0)/(AIR1-AIR0))
    return amp*u*(math.sin(t*3.1+seed)*0.6+math.sin(t*5.3+seed*1.7)*0.4)


def beam(d, x0, t, seed, amp, prog, col, wdt):
    """x0에서 아래로 내려오는 빛 줄기. prog(0~1)만큼 그려짐. 끝 x를 돌려줌."""
    yend = TOP_Y+(EYE_Y-60-TOP_Y)*prog
    pts = []
    y = TOP_Y
    while y <= yend:
        pts.append((x0+bend(y, t, seed, amp), y)); y += 12
    if len(pts) > 1: d.line(pts, fill=col, width=wdt, joint='curve')
    return pts[-1][0] if pts else x0


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky(d, NIGHT_T, NIGHT_B, 0, H)
    d.text((W/2, 80), '별은 반짝, 토성은 그대로', font=FBW, fill=(244, 240, 252), anchor='mm')
    # 일렁이는 공기(옅은 물결 띠)
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    aa = min(1, t/1.0)
    for k in range(6):
        yb = AIR0+18+k*34
        pts = [(x, yb+9*math.sin(x/70.0+t*2.2+k*1.3)) for x in range(0, W+20, 20)]
        ld.line(pts, fill=AIR+(int(110*aa),), width=10, joint='curve')
    im = Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB'); d = ImageDraw.Draw(im)

    prog = ease((t-1.4)/2.6)
    wig = min(1, max(0, (t-3.6)/1.2))          # 빛이 다 내려온 뒤 흔들림 시작
    # 별: 아주 작은 점 하나 → 빛 한 줄기
    k = twk(t, 1.0)
    sparkle(d, XS, TOP_Y-40, 8, STAR, 1.0)
    ex = beam(d, XS, t, 0.7, 70*wig, prog, STAR, 6)
    # 토성: 작은 동그라미(가까이 본 모습) → 여러 줄기
    saturn(d, XP, TOP_Y-40, 34)
    ends = []
    for b in range(NB):
        x0 = XP-48+b*16
        ends.append(beam(d, x0, t, 0.7+b*2.1, 70*wig, prog, SAT, 4))
    # 아이 눈에 보이는 모습(아래 동그란 창)
    a = min(1, max(0, (t-4.0)/0.6))
    if prog > 0.98 and a > 0.02:
        for cx in (XS, XP):
            d.ellipse([cx-90, EYE_Y-90, cx+90, EYE_Y+90], fill=mix(NIGHT_B, (70, 78, 124), a))
        # 별: 한 줄기라 통째로 휘청 → 자리·밝기 출렁
        dx = (ex-XS)*0.5
        kk = 0.5+0.5*math.sin(t*11.0)*wig
        sparkle(d, XS+dx, EYE_Y, (6+10*kk)*a, STAR, (0.4+0.6*kk)*a)
        # 토성: 여러 줄기가 서로 메워 → 가운데 그대로
        r = 22*a
        d.ellipse([XP-r, EYE_Y-r, XP+r, EYE_Y+r], fill=mix(NIGHT_B, SAT, a))
    # 아이 얼굴(가운데 아래, 올려다봄)
    face(d, W/2, 990, 78, 0, mood='wow')
    d.chord([W/2-86, 900, W/2+86, 1030], 180, 360, fill=HAT)
    d.rectangle([W/2-87, 955, W/2+87, 972], fill=(140, 176, 150))
    lab(im, '흔들 공기', (W/2, AIR0-46), LM, t, 2.0)
    lab(im, '한 줄: 휘청', (XS, AIR1+50), LT, t, 5.6)
    lab(im, '여러 줄: 그대로', (XP, AIR1+50), LG, t, 8.0)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/planet_no_twinkle_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('planet', s1, S1, s2, S2, out,
              preview=[(s1, int(1.0*F), S1), (s1, int(3.4*F), S1), (s2, int(3.0*F), S2), (s2, int(11.5*F), S2)])
