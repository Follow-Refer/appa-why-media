"""깜깜했는데 이제 곰돌이가 보여!(11/30): 상황(불 끈 잠자리, 선반 위 곰돌이가 천천히 보임) →
답(불 켜진 방에서 한쪽 눈만 안대로 가림 → 불 끔 → 안대 벗음 →
안 가린 눈으로 본 방: 깜깜 / 가린 눈으로 본 방: 곰돌이가 잘 보여).
사용: python3 example_dark_eyes_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import face, lab, KID_SHIRT, HAIR

FBW = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 58, index=1)
LT = (232, 150, 120); LM = (140, 160, 210)
NIGHT_T = (58, 62, 96); NIGHT_B = (82, 86, 124)
DAY_T = (250, 240, 222); DAY_B = (244, 236, 230)
BEAR = (196, 156, 120); BEAR_D = (170, 128, 96); BEAR_L = (232, 206, 180)
SHELF = (204, 180, 156); PILLOW = (246, 240, 250); BLANKET = (196, 214, 236); BLANKET_D = (170, 192, 222)
MASK = (190, 176, 222); MASK_D = (160, 146, 200)


def overlay(im, fn):
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(layer))
    im.paste(Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB'))


def bg(im, k):
    """k=0 밝은 방, 1 깜깜한 방."""
    d = ImageDraw.Draw(im)
    for y in range(H): d.line([(0, y), (W, y)], fill=mix(mix(DAY_T, DAY_B, y/H), mix(NIGHT_T, NIGHT_B, y/H), k))
    return d


def bear(d, x, y, s, a=255, tint=None):
    """곰돌이 인형. (x,y)=몸통 가운데."""
    def C(c):
        if tint: c = mix(c, tint[0], tint[1])
        return c+(a,)
    d.ellipse([x-60*s, y-50*s, x+60*s, y+70*s], fill=C(BEAR))                       # 몸통
    d.ellipse([x-30*s, y-10*s, x+30*s, y+45*s], fill=C(BEAR_L))                     # 배
    for dx in (-1, 1):
        d.ellipse([x+dx*62*s-24*s, y+10*s, x+dx*62*s+24*s, y+60*s], fill=C(BEAR))   # 팔(짧게)
        d.ellipse([x+dx*38*s-30*s, y+50*s, x+dx*38*s+30*s, y+92*s], fill=C(BEAR))   # 발
    hy = y-95*s
    for dx in (-1, 1):
        d.ellipse([x+dx*44*s-22*s, hy-58*s, x+dx*44*s+22*s, hy-14*s], fill=C(BEAR))  # 귀
        d.ellipse([x+dx*44*s-11*s, hy-47*s, x+dx*44*s+11*s, hy-25*s], fill=C(BEAR_L))
    d.ellipse([x-55*s, hy-48*s, x+55*s, hy+52*s], fill=C(BEAR))                     # 머리
    d.ellipse([x-24*s, hy+2*s, x+24*s, hy+38*s], fill=C(BEAR_L))                     # 주둥이
    d.ellipse([x-8*s, hy+6*s, x+8*s, hy+18*s], fill=C(BEAR_D))                       # 코
    for dx in (-1, 1):
        d.ellipse([x+dx*22*s-6*s, hy-14*s, x+dx*22*s+6*s, hy-2*s], fill=C((96, 80, 72)))


def bear_a(im, x, y, s, a, tint=None):
    if a <= 0: return
    overlay(im, lambda dl: bear(dl, x, y, s, int(255*a), tint))


def dim_layer(im, k):
    """얼굴 등 위에 밤 색을 덮어 어둡게."""
    if k <= 0: return
    overlay(im, lambda dl: dl.rectangle([0, 0, W, H], fill=NIGHT_T+(int(150*k),)))


# ---------------- 장면 1: 불 끈 잠자리, 곰돌이가 천천히 보임 ----------------
S1 = int(3.6*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = bg(im, 1)
    d.text((W/2, 80), '곰돌이가 보여!', font=FBW, fill=(244, 240, 252), anchor='mm')
    # 선반 + 곰돌이(천천히 보임)
    d.rounded_rectangle([640, 560, 1000, 584], radius=10, fill=mix(SHELF, NIGHT_T, 0.6))
    bear_a(im, 820, 460, 0.9, 0.08+0.8*ease((t-0.4)/2.6), tint=(NIGHT_T, 0.45))
    d = ImageDraw.Draw(im)
    # 침대: 베개 + 누운 아이 + 이불
    d.rounded_rectangle([40, 760, 1040, 1080], radius=40, fill=mix((246, 226, 214), NIGHT_T, 0.55))
    d.rounded_rectangle([70, 660, 420, 800], radius=60, fill=mix(PILLOW, NIGHT_T, 0.5))
    face(d, 250, 690, 110, 0, mood='wow' if t > 2.2 else 'smile')
    dim_layer(im, 0.45)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([300, 770, 1020, 1000], radius=70, fill=mix(BLANKET, NIGHT_T, 0.5))
    d.line([360, 830, 960, 830], fill=mix(BLANKET_D, NIGHT_T, 0.5), width=8)
    return im


# ---------------- 장면 2: 한쪽 눈 가리기 → 불 끔 → 두 눈으로 본 방 ----------------
S2 = int(15.4*F)
FX, FY, FR = 540, 760, 175
EYE_L = (FX-FR*0.38, FY+FR*0.08); EYE_R = (FX+FR*0.38, FY+FR*0.08)
OFF0, OFF1 = 5.2, 6.4      # 불 끄기
MASK_UP = (7.0, 8.4)       # 안대 벗기
VIEW_ON = 8.8


def mask(d, k_up, a):
    """오른쪽 눈(보는 사람 기준)만 덮는 부드러운 안대. k_up 0→1 위로 벗겨짐."""
    if a <= 0: return
    A = int(255*a)
    ex, ey = EYE_R; ey -= k_up*120
    d.line([FX-FR*0.98, FY-FR*0.05-k_up*120, ex, ey-6], fill=MASK_D+(A,), width=12)     # 끈
    d.ellipse([ex-62, ey-50, ex+62, ey+48], fill=MASK+(A,))
    d.arc([ex-40, ey-20, ex+40, ey+18], 20, 160, fill=MASK_D+(A,), width=5)


def view(im, cx, cy, r, bright, a):
    """그 눈으로 본 방: 둥근 창 안에 선반과 곰돌이."""
    if a <= 0: return
    A = int(255*a)
    def f(dl):
        dl.ellipse([cx-r-8, cy-r-8, cx+r+8, cy+r+8], fill=(255, 255, 255, A))
        dl.ellipse([cx-r, cy-r, cx+r, cy+r], fill=mix((30, 32, 52), (104, 110, 150), bright)+(A,))
        dl.rounded_rectangle([cx-r*0.7, cy+r*0.46, cx+r*0.7, cy+r*0.58], radius=6,
                             fill=mix((36, 38, 58), mix(SHELF, NIGHT_T, 0.4), bright)+(A,))
    overlay(im, f)
    ba = a*(0.04+0.96*bright)
    if ba > 0:
        overlay(im, lambda dl: bear(dl, cx, cy+r*0.02, r/230, int(255*ba), tint=(NIGHT_T, 0.5-0.3*bright)))


def dots(im, p0, p1, a):
    if a <= 0: return
    def f(dl):
        for k in range(1, 4):
            x = p0[0]+(p1[0]-p0[0])*k/4; y = p0[1]+(p1[1]-p0[1])*k/4; r = 7+k*3
            dl.ellipse([x-r, y-r, x+r, y+r], fill=(255, 255, 255, int(230*a)))
    overlay(im, f)


def s2(i, n):
    t = i/F
    dk = ease((t-OFF0)/(OFF1-OFF0))
    im = Image.new('RGB', (W, H)); d = bg(im, dk)
    # 천장 전등
    d.line([540, 0, 540, 40], fill=mix((200, 190, 180), (110, 112, 140), dk), width=6)
    d.chord([480, 30, 600, 110], 180, 360, fill=mix((250, 222, 150), (110, 112, 140), dk))
    if dk < 1:
        overlay(im, lambda dl: dl.ellipse([440, 20, 640, 140], fill=(255, 236, 170, int(90*(1-dk)))))
    d = ImageDraw.Draw(im)
    # 아이 얼굴(크게) + 어깨
    d.rounded_rectangle([FX-260, FY+FR*0.8, FX+260, H+40], radius=120, fill=KID_SHIRT)
    face(d, FX, FY, FR, 0, mood='wow' if t > VIEW_ON+0.8 else 'smile')
    dim_layer(im, 0.5*dk)
    # 안대
    up = ease((t-MASK_UP[0])/(MASK_UP[1]-MASK_UP[0]))
    overlay(im, lambda dl: mask(dl, up, 1))
    lab(im, '가린 눈', (EYE_R[0]+200, EYE_R[1]-40), LM, t, 0.8, OFF0)
    # 두 눈으로 본 방
    va = ease((t-VIEW_ON)/0.8)
    L, R_ = (285, 330), (795, 330)
    dots(im, (EYE_L[0], EYE_L[1]-60), (L[0]+40, L[1]+180), va)
    dots(im, (EYE_R[0], EYE_R[1]-60), (R_[0]-40, R_[1]+180), va)
    view(im, L[0], L[1], 200, 0.0, va)
    view(im, R_[0], R_[1], 200, ease((t-VIEW_ON-0.6)/1.6), va)
    lab(im, '깜깜', (L[0], 70), LT, t, VIEW_ON+1.0)
    lab(im, '잘 보여', (R_[0], 70), LM, t, VIEW_ON+2.2)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/dark_eyes_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('darkeyes', s1, S1, s2, S2, out,
              preview=[(s1, int(3.2*F), S1), (s2, int(3.0*F), S2), (s2, int(7.6*F), S2), (s2, int(14.5*F), S2)])
