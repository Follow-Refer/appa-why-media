"""천장에 초록 양말이 있어!(12/24): 상황(잠자리 그림책의 빨간 양말 → 천장 보니 청록 양말)
→ 답(빨간 양말·노란 별·파란 공을 오래 보기 → 흰 종이에 반대 색이 떠오름 → 눈을 돌리면 같이 따라옴).
사용: python3 example_green_sock_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import lab, FBW, LT, LM, LG, HAIR, ROOM_T, ROOM_B, BLANKET, BLANKET_D, KID_SHIRT

CHEEK = (250, 206, 196)
RED = (232, 112, 112); RED_D = (210, 92, 96)
CYAN = (120, 206, 206)
STAR = (246, 206, 110); STAR_G = (140, 156, 228)
BALL = (120, 146, 214); BALL_G = (240, 214, 130)
PAPER = (255, 255, 255); BOOKC = (246, 226, 214); BOOKC_D = (226, 196, 180)


def face(d, cx, cy, r, gx=0.0, gy=0.0, mood='smile'):
    for sx in (-1, 1):
        d.ellipse([cx+sx*r*0.98-r*0.15, cy-r*0.08, cx+sx*r*0.98+r*0.15, cy+r*0.26], fill=SKIN)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN)
    d.chord([cx-r-2, cy-r-6, cx+r+2, cy+r*0.16], 180, 360, fill=HAIR)
    ey = cy+r*0.12
    for sx in (-1, 1):
        ex = cx+sx*r*0.38; w = r*0.25; h = r*0.2
        d.ellipse([ex-w, ey-h, ex+w, ey+h], fill=(255, 255, 255), outline=(206, 180, 164), width=max(2, int(r*0.02)))
        p = r*0.115; px = ex+gx*(w-p*1.1); py = ey+gy*(h-p*1.05)
        d.ellipse([px-p, py-p, px+p, py+p], fill=INK)
        d.ellipse([px-p*0.5, py-p*0.6, px, py-p*0.1], fill=(255, 255, 255))
        d.ellipse([cx+sx*r*0.62-r*0.14, cy+r*0.36, cx+sx*r*0.62+r*0.14, cy+r*0.52], fill=CHEEK)
    my = cy+r*0.58
    if mood == 'wow': d.ellipse([cx-r*0.11, my-r*0.05, cx+r*0.11, my+r*0.18], fill=(200, 110, 118))
    else: d.arc([cx-r*0.24, my-r*0.16, cx+r*0.24, my+r*0.14], 20, 160, fill=LIP, width=max(3, int(r*0.06)))


def sock(d, x, y, s, col, cuff=None):
    """크리스마스 양말: 위 테두리 + 다리 + 오른쪽으로 향한 발."""
    d.rounded_rectangle([x-48*s, y-90*s, x+48*s, y+50*s], radius=int(10*s), fill=col)
    d.ellipse([x-48*s, y+0*s, x+110*s, y+100*s], fill=col)
    d.rectangle([x-48*s, y+10*s, x+48*s, y+52*s], fill=col)
    d.rounded_rectangle([x-60*s, y-128*s, x+60*s, y-84*s], radius=int(18*s), fill=cuff or col)


def star(d, x, y, r, col):
    pts = []
    for k in range(10):
        a = -math.pi/2+k*math.pi/5; rr = r if k % 2 == 0 else r*0.45
        pts.append((x+rr*math.cos(a), y+rr*math.sin(a)))
    d.polygon(pts, fill=col)


def ball(d, x, y, r, col):
    d.ellipse([x-r, y-r, x+r, y+r], fill=col)


def overlay(im, draw_fn, a):
    if a <= 0: return im
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(layer))
    layer.putalpha(layer.getchannel('A').point(lambda v: int(v*a)))
    return Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')


# ---------------- 장면 1: 잠자리, 그림책의 빨간 양말 → 천장에 청록 양말 ----------------
S1 = int(4.4*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), ROOM_B); d = ImageDraw.Draw(im)
    for y in range(0, 520):
        d.line([(0, y), (W, y)], fill=mix(ROOM_T, ROOM_B, y/520))
    d.text((W/2, 80), '천장에 초록 양말이!', font=FBW, fill=TXT, anchor='mm')
    # 베개와 이불
    d.ellipse([250, 600, 830, 900], fill=(250, 246, 250))
    d.rounded_rectangle([90, 900, 990, 1160], radius=80, fill=BLANKET)
    d.line([(140, 950), (940, 950)], fill=BLANKET_D, width=6)
    up = ease((t-1.7)/0.8)
    face(d, 540, 760, 150, 0, 0.9-1.9*up, 'wow' if t > 2.8 else 'smile')
    # 그림책: 처음엔 얼굴 아래 앞에, 고개 들면 아래로 내려감
    by = 1000+200*ease((t-1.5)/0.9)
    if by < H+40:
        d.rounded_rectangle([330, by-170, 750, by+150], radius=22, fill=BOOKC, outline=BOOKC_D, width=6)
        d.line([(540, by-170), (540, by+150)], fill=BOOKC_D, width=5)
        sock(d, 640, by+10, 0.85, RED, cuff=PAPER)
        star(d, 435, by-20, 55, STAR)
    # 천장의 청록 양말(흐릿하게 떠오름)
    g = ease((t-2.5)/1.0)
    im = overlay(im, lambda ld: sock(ld, 520, 330, 1.25, CYAN+(255,)), 0.75*g)
    return im


# ---------------- 장면 2: 오래 보기 → 반대 색 → 눈 따라 이동 ----------------
S2 = int(14.6*F)
CARD = (120, 225, 960, 705)
ITEMS = [(300, 470), (540, 450), (780, 470)]
T_STARE = (0.8, 4.8); T_OFF = 4.8; T_GHOST = 6.0; T_MOVE = 10.0


def shapes(d, cols, dx=0):
    (x1, y1), (x2, y2), (x3, y3) = ITEMS
    sock(d, x1-20+dx, y1+10, 1.0, cols[0])
    star(d, x2+dx, y2, 95, cols[1])
    ball(d, x3+dx, y3, 82, cols[2])


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '오래 보다가 하얀 데를 보면', font=FBW, fill=TXT, anchor='mm')
    d.rounded_rectangle(CARD, radius=40, fill=PAPER, outline=(222, 216, 232), width=4)
    # 원래 그림(오래 보기)
    a = ease(t/0.6)*(1-ease((t-T_OFF)/0.8))
    im = overlay(im, lambda ld: shapes(ld, [RED+(255,), STAR+(255,), BALL+(255,)]), a)
    # 반대 색 잔상, 눈을 돌리면 따라감
    mv = ease((t-T_MOVE)/1.4)
    g = 0.85*ease((t-T_GHOST)/1.2)
    im = overlay(im, lambda ld: shapes(ld, [CYAN+(255,), STAR_G+(255,), BALL_G+(255,)], dx=int(70*mv)), g)
    d = ImageDraw.Draw(im)
    # 아래: 그림을 올려다보는 아이
    d.rounded_rectangle([370, 960, 710, 1200], radius=80, fill=KID_SHIRT)
    face(d, 540, 850, 120, 0.9*mv, -0.9, 'wow' if T_GHOST+0.6 < t < T_MOVE else 'smile')
    # 오래 보기 동안 점 세 개가 하나씩 켜짐(시간 흐름)
    if T_STARE[0] < t < T_OFF+0.6:
        fa = 1-ease((t-T_OFF)/0.6)
        for k in range(3):
            on = t > T_STARE[0]+0.6+k*1.2
            col = mix(BG, LT if on else (214, 208, 224), fa)
            d.ellipse([500+k*40-11, 655-11, 500+k*40+11, 655+11], fill=col)
    lab(im, '오래 보기', (540, 160), LT, t, 1.0, T_OFF+0.2)
    lab(im, '반대 색', (540, 160), LM, t, T_GHOST+0.8, T_MOVE-0.3)
    lab(im, '눈 따라와', (540, 160), LG, t, T_MOVE+0.4)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/green_sock_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('greensock', s1, S1, s2, S2, out,
              preview=[(s1, int(3.8*F), S1), (s2, int(3.0*F), S2), (s2, int(8.5*F), S2), (s2, int(13.5*F), S2)])
