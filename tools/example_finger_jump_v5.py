"""한쪽 눈 감으니까 손가락이 점프했어!(12/11): 상황(잠자리, 아이가 별 무드등을 손가락으로 가리키고 한쪽 눈을 감음 → '점프!')
→ 답(아이 눈에 보이는 장면: 두 눈 뜨면 손가락이 별 위 → 한쪽 눈 감으면 그대로 → 다른 눈 감으면 손가락이 휙 → 그대로였던 눈 = 대장 눈).
사용: python3 example_finger_jump_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from PIL import ImageFilter
from example_yawn_catch_v5 import lab, FBW, LT, LM, LG

HAIR = (120, 96, 82); NIGHT_T, NIGHT_B = (92, 96, 146), (140, 136, 182)
WALL_T, WALL_B = (206, 200, 228), (232, 226, 240)
STAR = (250, 222, 140); STAR_HI = (255, 244, 200); SHELF = (196, 172, 150)
BLANKET = (196, 214, 236); BLANKET_D = (170, 192, 222); PILLOW = (236, 232, 244)
NAIL = (252, 236, 226); SLEEVE = (246, 200, 150); SLEEVE_D = (226, 176, 128)
CHEEK = (250, 206, 196)


def composite(im, layer):
    return Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')


def grad(top, bot):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for yy in range(H): d.line([(0, yy), (W, yy)], fill=mix(top, bot, yy/H))
    return im, d


def star_pts(cx, cy, r):
    pts = []
    for k in range(10):
        a = -math.pi/2+k*math.pi/5; rr = r if k % 2 == 0 else r*0.48
        pts.append((cx+rr*math.cos(a), cy+rr*math.sin(a)))
    return pts


def star_lamp(im, cx, cy, r):
    glow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(glow).ellipse([cx-r*2.1, cy-r*2.1, cx+r*2.1, cy+r*2.1], fill=150)
    glow = glow.filter(ImageFilter.GaussianBlur(r*0.8))
    layer = Image.new('RGBA', im.size, STAR_HI+(0,)); layer.putalpha(glow)
    im = composite(im, layer); d = ImageDraw.Draw(im)
    d.polygon(star_pts(cx, cy, r), fill=STAR)
    d.polygon(star_pts(cx-r*0.08, cy-r*0.08, r*0.45), fill=STAR_HI)
    return im


def face(d, cx, cy, r, close=None, mood='smile', mark=None):
    """정면 얼굴. close: 'L'/'R'(보는 사람 기준 왼쪽/오른쪽 눈 감음). mark: 반짝이를 달 눈."""
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN)
    d.chord([cx-r-2, cy-r-6, cx+r+2, cy+r*0.38], 180, 360, fill=HAIR)
    ex = r*0.38; ey = cy+r*0.10; er = r*0.10
    for side, sx in (('L', cx-ex), ('R', cx+ex)):
        if close == side:
            d.arc([sx-er*1.7, ey-er*1.3, sx+er*1.7, ey+er*1.3], 200, 340, fill=INK, width=max(3, int(r*0.07)))
        else:
            d.ellipse([sx-er, ey-er*1.15, sx+er, ey+er*1.15], fill=INK)
            d.ellipse([sx-er*0.45, ey-er*0.8, sx-er*0.05, ey-er*0.35], fill=(255, 255, 255))
        if mark == side:
            d.ellipse([sx-er*2.6, ey-er*2.6, sx+er*2.6, ey+er*2.6], outline=STAR, width=max(3, int(r*0.07)))
    my = cy+r*0.52
    if mood == 'wow':
        d.ellipse([cx-r*0.15, my-r*0.06, cx+r*0.15, my+r*0.22], fill=MOUTH if 'MOUTH' in globals() else (200, 110, 118))
    else:
        d.arc([cx-r*0.26, my-r*0.16, cx+r*0.26, my+r*0.16], 20, 160, fill=LIP, width=max(3, int(r*0.07)))
    d.ellipse([cx-r*0.72, cy+r*0.30, cx-r*0.46, cy+r*0.48], fill=CHEEK)
    d.ellipse([cx+r*0.46, cy+r*0.30, cx+r*0.72, cy+r*0.48], fill=CHEEK)


def pointing_hand(d, fx, tip, s, cuff=True):
    """오른손 등이 보이는 검지 가리키기. fx=검지 가운데 x, tip=손끝 y. 주먹은 검지 오른쪽으로, 엄지는 아래 앞쪽."""
    fw = 50*s; kx = fx+85*s; ktop = tip+330*s
    if cuff:
        d.rounded_rectangle([kx-175*s, ktop+225*s, kx+175*s, H+80], radius=int(60*s), fill=SLEEVE)
        d.rounded_rectangle([kx-183*s, ktop+215*s, kx+183*s, ktop+262*s], radius=int(22*s), fill=SLEEVE_D)
    d.rounded_rectangle([kx-150*s, ktop, kx+150*s, ktop+240*s], radius=int(80*s), fill=SKIN)
    # 접힌 손가락 세 개(위쪽 마디 둥글게)
    for j in range(3):
        cx = fx+80*s+j*62*s
        d.ellipse([cx-36*s, ktop-26*s, cx+36*s, ktop+46*s], fill=SKIN)
        d.arc([cx-36*s, ktop-26*s, cx+36*s, ktop+46*s], 200, 340, fill=(236, 206, 180), width=max(2, int(5*s)))
    # 검지
    d.rounded_rectangle([fx-fw, tip, fx+fw, ktop+80*s], radius=int(fw), fill=SKIN)
    d.rounded_rectangle([fx-30*s, tip+12*s, fx+30*s, tip+68*s], radius=int(24*s), fill=NAIL)
    d.arc([fx-34*s, tip+170*s, fx+34*s, tip+210*s], 200, 340, fill=(236, 206, 180), width=max(2, int(4*s)))
    # 엄지: 주먹 앞을 비스듬히 가로질러
    d.rounded_rectangle([fx-40*s, ktop+120*s, fx+150*s, ktop+182*s], radius=int(31*s), fill=(248, 220, 192))
    d.arc([fx-40*s, ktop+120*s, fx+150*s, ktop+182*s], 20, 160, fill=(236, 206, 180), width=max(2, int(4*s)))


# ---------------- 장면 1: 잠자리, 별 무드등 가리키며 한쪽 눈 감기 ----------------
S1 = int(4.0*F)
T_WINK = 1.3
def s1(i, n):
    t = i/F; im, d = grad(NIGHT_T, NIGHT_B)
    d.text((W/2, 80), '손가락이 점프했어!', font=FBW, fill=(244, 240, 252), anchor='mm')
    # 선반 + 별 무드등(오른쪽 위)
    d.rounded_rectangle([700, 400, 980, 424], radius=10, fill=SHELF)
    im = star_lamp(im, 840, 320, 74); d = ImageDraw.Draw(im)
    # 베개 + 얼굴 + 이불
    d.rounded_rectangle([110, 520, 560, 700], radius=60, fill=PILLOW)
    face(d, 330, 560, 150, close='L' if t > T_WINK else None, mood='wow' if t > T_WINK+0.6 else 'smile')
    d.rounded_rectangle([0, 720, W, H+40], radius=60, fill=BLANKET)
    for x in range(60, W, 170): d.line([x, 740, x-40, H], fill=BLANKET_D, width=8)
    # 이불 위로 나온 손(얼굴 오른쪽, 이불 가장자리에서 짧게)
    hx = 560; jump = 0
    if t > T_WINK:   # 점프: 살짝 흔들림 표시
        jump = 10*math.sin((t-T_WINK)*18)*max(0, 1-(t-T_WINK)/0.8)
    pointing_hand(d, hx+jump, 540, 0.42, cuff=False)
    d.rounded_rectangle([0, 720, W, H+40], radius=60, fill=BLANKET)
    for x in range(60, W, 170): d.line([x, 740, x-40, H], fill=BLANKET_D, width=8)
    lab(im, '점프!', (hx+150, 470), LT, t, T_WINK+0.5)
    return im


# ---------------- 장면 2: 아이 눈에 보이는 장면 ----------------
S2 = int(14.0*F)
SX, SY, SR = 540, 330, 92          # 별 무드등
FX0, FTIP = 540, 430               # 손가락(두 눈 뜰 때 별 바로 아래)
JUMP = 250                         # 대장 눈 감으면 오른쪽으로 휙
T_A = (2.2, 5.6)                   # 대장 아닌 눈 감음 → 그대로
T_B = (6.6, 10.0)                  # 대장 눈 감음 → 휙
T_END = 10.6                       # 두 눈 다시 뜸, 대장 눈 표시
ICON = (180, 250, 96)


def finger(im, fx):
    pointing_hand(ImageDraw.Draw(im), fx, FTIP, 1.0)
    return im


def s2(i, n):
    t = i/F; im, d = grad(WALL_T, WALL_B)
    d.text((W/2, 80), '대장 눈은 어느 쪽?', font=FBW, fill=TXT, anchor='mm')
    d.rounded_rectangle([SX-170, SY+SR+6, SX+170, SY+SR+34], radius=12, fill=SHELF)
    im = star_lamp(im, SX, SY, SR)
    # 손가락 위치
    if T_B[0] <= t < T_B[1]:
        k = ease((t-T_B[0]-0.3)/0.9)
    elif T_B[1] <= t:
        k = 1-ease((t-T_B[1])/0.9)
    else:
        k = 0
    im = finger(im, FX0+JUMP*k)
    d = ImageDraw.Draw(im)
    # 왼쪽 위 얼굴 아이콘: 지금 어느 눈을 감았는지
    close = None
    if T_A[0] <= t < T_A[1]: close = 'R'      # 보는 사람 기준 오른쪽 = 아이 왼눈
    if T_B[0] <= t < T_B[1]: close = 'L'      # 아이 오른눈(대장 눈)
    ix, iy, ir = ICON
    d.ellipse([ix-ir-14, iy-ir-14, ix+ir+14, iy+ir+14], fill=(255, 255, 255))
    face(d, ix, iy, ir, close=close, mark='L' if t >= T_END+0.3 else None)
    lab(im, '그대로', (FX0-230, 560), LG, t, T_A[0]+0.8, T_A[1]-0.2)
    lab(im, '휙!', (FX0+JUMP-190, 560), LT, t, T_B[0]+1.0, T_B[1]-0.2)
    lab(im, '대장 눈', (ix, iy+ir+70), LM, t, T_END+0.6)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/finger_jump_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('fingerjump', s1, S1, s2, S2, out,
              preview=[(s1, int(3.2*F), S1), (s2, int(4.5*F), S2), (s2, int(8.6*F), S2), (s2, int(12.5*F), S2)])
