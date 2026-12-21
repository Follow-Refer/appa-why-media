"""달이 작아졌어!(12/22): 상황(하원길 아파트 사이 커다란 달 → 밤에 머리 위 조그만 달, 아이 '작아졌어!')
→ 답(같은 동네를 아이 눈으로: 팔 쭉 뻗은 검지손톱이 낮은 달을 쏙 가림 → 달이 높이 올라가도 손톱 하나로 또 쏙.
   남은 그림: '아까 달' 자리 점선 동그라미와 '지금 달'이 같은 크기).
사용: python3 example_moon_shrink_v5.py out.mp4 [preview.png]"""
import sys, math, random
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import lab, stander, KID_SHIRT, DAD_SHIRT

FBW = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 58, index=1)
LT = (232, 150, 120); LM = (140, 160, 210); LY = (226, 186, 110)
DUSK_T, DUSK_B = (150, 150, 206), (246, 206, 186)
NIGHT_T, NIGHT_B = (70, 78, 128), (118, 118, 168)
BLD = [(196, 186, 214), (186, 196, 218), (204, 192, 208)]
BLD_N = [(98, 100, 146), (92, 104, 148), (106, 100, 140)]
WIN_N = (246, 222, 150)
GROUND, GROUND_N = (186, 196, 186), (92, 110, 120)
GY = 860
MOON_LOW, MOON_HIGH = (540, 700), (720, 250)
R = 46


def sky(d, night):
    top = mix(DUSK_T, NIGHT_T, night); bot = mix(DUSK_B, NIGHT_B, night)
    for yy in range(GY+20):
        d.line([(0, yy), (W, yy)], fill=mix(top, bot, yy/GY))


def town(d, night, lights):
    rnd = random.Random(5)
    xs = [(-20, 140, 600), (140, 290, 540), (290, 430, 650), (650, 800, 620), (800, 940, 560), (940, 1100, 640)]
    for j, (x0, x1, top) in enumerate(xs):
        col = mix(BLD[j % 3], BLD_N[j % 3], night)
        d.rounded_rectangle([x0, top, x1-12, GY+20], radius=18, fill=col)
        for wy in range(top+40, GY-30, 62):
            for wx in range(x0+24, x1-40, 46):
                on = rnd.random() < 0.55
                wc = mix(mix(col, (236, 240, 250), 0.3), WIN_N, lights if on else 0)
                d.rounded_rectangle([wx, wy, wx+22, wy+30], radius=5, fill=wc)
    d.rectangle([0, GY, W, H], fill=mix(GROUND, GROUND_N, night))


def moon(d, cx, cy, r, warm):
    col = mix((252, 244, 206), (250, 214, 160), warm)
    glow = mix(col, (255, 255, 255), 0.3)
    d.ellipse([cx-r*1.35, cy-r*1.35, cx+r*1.35, cy+r*1.35], fill=mix(glow, (200, 196, 220), 0.55))
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=col)
    cr = mix(col, (220, 200, 170), 0.35)
    for (ox, oy, k) in ((-0.3, -0.25, 0.22), (0.28, 0.1, 0.16), (-0.05, 0.38, 0.12)):
        d.ellipse([cx+ox*r-k*r, cy+oy*r-k*r, cx+ox*r+k*r, cy+oy*r+k*r], fill=cr)


def ghost(d, cx, cy, r, a, bgc):
    if a <= 0: return
    c = mix(bgc, (255, 255, 255), 0.75*a)
    for q in range(24):
        th0 = q/24*2*math.pi
        d.arc([cx-r, cy-r, cx+r, cy+r], math.degrees(th0), math.degrees(th0)+8, fill=c, width=6)


def hand(d, tip_x, tip_y):
    """아이 눈으로 본 내 손: 팔 쭉, 검지 세움. 손끝(손톱 가운데) = (tip_x, tip_y). 팔은 오른쪽 아래 화면 밖으로."""
    sk = SKIN; sk_d = (236, 204, 176); sl = KID_SHIRT
    fw = 108                              # 검지 굵기(손톱이 달보다 넉넉히 큼)
    fx0, fx1 = tip_x-fw/2, tip_x+fw/2
    ftop = tip_y-62; fbot = tip_y+190
    # 팔(소매): 주먹 아래에서 오른쪽 아래 화면 밖으로
    fist_cx, fist_cy = tip_x+30, fbot+90
    ex, ey = fist_cx+260, H+260
    ang = math.atan2(ey-fist_cy, ex-fist_cx); nx, ny = -math.sin(ang), math.cos(ang); hw = 95
    d.polygon([(fist_cx+nx*hw, fist_cy+ny*hw), (ex+nx*hw, ey+ny*hw), (ex-nx*hw, ey-ny*hw), (fist_cx-nx*hw, fist_cy-ny*hw)], fill=sk_d)
    sx, sy = fist_cx+(ex-fist_cx)*0.38, fist_cy+(ey-fist_cy)*0.38
    d.polygon([(sx+nx*(hw+12), sy+ny*(hw+12)), (ex+nx*(hw+12), ey+ny*(hw+12)), (ex-nx*(hw+12), ey-ny*(hw+12)), (sx-nx*(hw+12), sy-ny*(hw+12))], fill=sl)
    # 주먹
    d.rounded_rectangle([fist_cx-120, fbot-20, fist_cx+110, fbot+170], radius=80, fill=sk)
    for k in range(3):   # 접힌 손가락 마디선
        yy = fbot+40+k*40
        d.arc([fist_cx-60, yy-24, fist_cx+100, yy+24], 200, 340, fill=sk_d, width=5)
    # 엄지
    d.rounded_rectangle([fist_cx-140, fbot+30, fist_cx-50, fbot+110], radius=40, fill=sk)
    # 검지
    d.rounded_rectangle([fx0, ftop, fx1, fbot+30], radius=int(fw/2), fill=sk)
    d.arc([fx0+16, fbot-60, fx1-16, fbot-30], 200, 340, fill=sk_d, width=4)
    # 손톱
    d.rounded_rectangle([tip_x-40, tip_y-50, tip_x+40, tip_y+44], radius=36, fill=(250, 218, 214), outline=(236, 196, 190), width=4)


# ---------------- 장면 1: 하원길 큰 달 → 밤 작은 달 ----------------
S1 = int(3.6*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    p = ease((t-1.2)/1.6)
    night = p
    sky(d, night)
    mx = MOON_LOW[0]+(MOON_HIGH[0]-MOON_LOW[0])*p; my = MOON_LOW[1]-30+(MOON_HIGH[1]-MOON_LOW[1]+30)*p
    moon(d, mx, my, 150+(R-150)*p, 1-p)
    town(d, night, night)
    stander(d, 230, 1050, 0.62, 0, DAD_SHIRT, 70, mood='smile')
    stander(d, 380, 1050, 0.48, 0, KID_SHIRT, 62, mood='wow')
    ta = min(1, max(0, (t-1.8)/0.5))
    if ta > 0:
        bgc = mix(DUSK_T, NIGHT_T, night)
        d.text((W/2, 80), '달이 작아졌어!', font=FBW, fill=mix(bgc, (244, 240, 252), ta), anchor='mm')
    return im


# ---------------- 장면 2: 내 손톱으로 대 보기 ----------------
S2 = int(17.0*F)
HAND_OFF = 820     # 손이 내려가 있을 때 아래로 밀리는 거리


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    rise = ease((t-5.4)/3.6)
    night = 0.15+0.85*rise
    mx = MOON_LOW[0]+(MOON_HIGH[0]-MOON_LOW[0])*rise; my = MOON_LOW[1]+(MOON_HIGH[1]-MOON_LOW[1])*rise
    sky(d, night)
    ga = min(1, max(0, (t-8.6)/0.8))
    bg_low = mix(mix(DUSK_T, NIGHT_T, night), mix(DUSK_B, NIGHT_B, night), MOON_LOW[1]/GY)
    moon(d, mx, my, R, 1-rise)
    town(d, night, rise)
    ghost(d, *MOON_LOW, R, ga, bg_low)
    # 손: 1~3초 올라옴(낮은 달), 4.6~5.4 내려감, 9~10.8 올라옴(높은 달), 12.2~13 내려감
    up = ease((t-1.0)/2.0)*(1-ease((t-4.6)/0.8))
    up2 = ease((t-9.0)/1.8)*(1-ease((t-12.2)/0.8))
    if up > 0.001:
        hand(d, MOON_LOW[0], MOON_LOW[1]+HAND_OFF*(1-up))
    if up2 > 0.001:
        hand(d, MOON_HIGH[0], MOON_HIGH[1]+HAND_OFF*(1-up2))
    lab(im, '손톱 하나', (MOON_LOW[0]-250, MOON_LOW[1]-40), LT, t, 2.8, 5.0)
    lab(im, '손톱 하나', (MOON_HIGH[0]-260, MOON_HIGH[1]+10), LT, t, 10.6, 12.6)
    lab(im, '아까 달', (MOON_LOW[0], MOON_LOW[1]+105), LY, t, 13.2)
    lab(im, '지금 달', (MOON_HIGH[0], MOON_HIGH[1]+105), LM, t, 13.6)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/moon_shrink_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('moon_shrink', s1, S1, s2, S2, out,
              preview=[(s1, int(0.8*F), S1), (s2, int(4.0*F), S2), (s2, int(11.5*F), S2), (s2, int(16.0*F), S2)])
