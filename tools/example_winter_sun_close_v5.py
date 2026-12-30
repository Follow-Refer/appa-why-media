"""겨울엔 해님이 멀리 가서 추워?(12/31): 상황(하원길 찬바람, 목도리 한 아이가 오들오들 → 낮게 뜬 해님)
→ 답(같은 굵기의 햇빛 다발이 높이 뜬 해님에선 똑바로 와서 땅에 작고 진한 빛 자리,
   해님이 낮게 내려가면 비스듬히 와서 길쭉하고 흐린 빛 자리로 퍼짐).
사용: python3 example_winter_sun_close_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import lab, LT, LM, LG, KID_SHIRT
from example_sun_sneeze_v5 import body, sun, FBW, SUN

SUM_T = (178, 212, 240); SUM_B = (232, 240, 236)
WIN_T = (206, 212, 230); WIN_B = (238, 236, 242)
GROUND = (220, 214, 200); GROUND_TOP = (232, 228, 216)
SCARF = (226, 140, 130); SCARF_D = (204, 118, 112)
COAT = (170, 186, 214)


def sky(d, top, bot):
    for yy in range(H): d.line([(0, yy), (W, yy)], fill=mix(top, bot, yy/H))


def scarf(d, cx, hy, hr, s=1.0):
    y = hy+hr-14*s
    d.rounded_rectangle([cx-hr*0.95, y, cx+hr*0.95, y+42*s], radius=int(20*s), fill=SCARF)
    d.rounded_rectangle([cx+hr*0.25, y+20*s, cx+hr*0.6, y+110*s], radius=int(14*s), fill=SCARF_D)


def wind(im, t, y0, n=4):
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    for k in range(n):
        x = ((t*420 + k*300) % (W+400)) - 200
        y = y0 + k*70 + 14*math.sin(t*3+k)
        ld.arc([x-90, y-26, x+90, y+26], 200, 340, fill=(255, 255, 255, 200), width=8)
    im.paste(Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB'))


# ---------------- 장면 1: 하원길 찬바람 ----------------
GY = 900
S1 = int(3.8*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky(d, WIN_T, WIN_B)
    sun(d, 150, 640, 56, t, bg=WIN_B)
    d.rectangle([0, GY-20, W, H], fill=GROUND)
    # 나무 두 그루(잎 없는 겨울나무 대신 단순한 동그란 나무, 연한 색)
    for tx in (300, 880):
        d.rectangle([tx-14, GY-260, tx+14, GY-20], fill=(186, 160, 140))
        d.ellipse([tx-90, GY-420, tx+90, GY-230], fill=(196, 210, 198))
    shiver = 5*math.sin(t*40) if t > 1.0 else 0
    u = ease(t/1.2); x = 470 + 120*u + shiver
    step = math.sin(t*9) if t < 1.2 else 0.0
    hy, hr, _ = body(d, x, GY, 1.0, COAT, 84, step=step, mood='wow' if t > 1.4 else 'smile')
    scarf(d, x, hy, hr)
    wind(im, t, 300)
    d = ImageDraw.Draw(im)
    d.text((W/2, 80), '해님이 멀리 가서 추워?', font=FBW, fill=TXT, anchor='mm')
    return im


# ---------------- 장면 2: 높은 해님 → 낮은 해님 ----------------
S2 = int(13.0*F)
PX, GY2 = 600, 800          # 빛이 닿는 땅 한가운데
R = 560                     # 해님까지 거리(화면)
BW = 210                    # 햇빛 다발 굵기(늘 같음)
TH_S, TH_W = 76, 29         # 여름·겨울 한낮 해 높이(도, 서울 기준 근사)
T_MOVE0, T_MOVE1 = 5.0, 8.8


def theta(t):
    return TH_S + (TH_W-TH_S)*ease((t-T_MOVE0)/(T_MOVE1-T_MOVE0))


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    th = theta(t); k = (TH_S-th)/(TH_S-TH_W)
    sky(d, mix(SUM_T, WIN_T, k), mix(SUM_B, WIN_B, k))
    # 땅(윗면이 보이게)
    d.rectangle([0, GY2-50, W, H], fill=GROUND)
    d.rectangle([0, GY2-50, W, GY2+50], fill=GROUND_TOP)
    r = math.radians(th); dx, dy = math.cos(r), math.sin(r)
    sx, sy = PX - R*dx, GY2 - R*dy
    # 햇빛 다발: 해님에서 땅까지, 굵기는 늘 같음
    ba = min(1, max(0, (t-0.4)/0.8))
    half = BW/(2*math.sin(r))
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    nx, ny = -dy, dx   # 다발에 수직
    g1 = (PX-half, GY2); g2 = (PX+half, GY2)
    L = R-70
    c = (PX-dx*L, GY2-dy*L)
    def back(g):
        sd = (g[0]-c[0])*dx + (g[1]-c[1])*dy
        return (g[0]-dx*sd, g[1]-dy*sd)
    ld.polygon([back(g1), back(g2), g2, g1], fill=(255, 230, 150, int(110*ba)))
    # 빛 자리: 넓이는 1/sin, 진하기는 sin
    pa = int(255*ba*(0.42+0.58*(math.sin(r)-math.sin(math.radians(TH_W)))/(math.sin(math.radians(TH_S))-math.sin(math.radians(TH_W)))))
    ld.ellipse([PX-half, GY2-34, PX+half, GY2+34], fill=(255, 214, 110, pa))
    im.paste(Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')); d = ImageDraw.Draw(im)
    sun(d, sx, sy, 62, t, bg=mix(SUM_B, WIN_B, k))
    # 아이: 빛 자리 오른쪽에 서서 봄
    kx = 930
    body(d, kx, GY2+20, 0.62, KID_SHIRT, 54, mood='wow' if t > T_MOVE1 else 'smile')
    d.text((W/2, 80), '해님이 낮게 뜨면?', font=FBW, fill=TXT, anchor='mm')
    lab(im, '여름', (sx+185, sy-10), LT, t, 1.3, T_MOVE0-0.2)
    lab(im, '똑바로', (PX, GY2+120), LG, t, 2.2, T_MOVE0-0.2)
    lab(im, '겨울', (sx+40, sy-140), LM, t, T_MOVE1+0.1)
    lab(im, '비스듬히', (PX, GY2+120), LM, t, T_MOVE1+0.7)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/winter_sun_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('wintersun', s1, S1, s2, S2, out,
              preview=[(s1, int(2.6*F), S1), (s2, int(3.5*F), S2), (s2, int(7.0*F), S2), (s2, int(12.5*F), S2)])
