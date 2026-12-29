"""해님 보니까 에취!(12/30): 상황(유치원 현관에서 햇빛 아래로 나오자 에취 → 아이 깜짝)
→ 답(엄마·아빠·아이가 어두운 곳에 있다가 갑자기 환해짐 → 아빠랑 아이만 에취 에취, 엄마는 멀쩡 → '아빠 닮았네').
사용: python3 example_sun_sneeze_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import lab, LT, LM, LG, HAIR, DAD_SHIRT, KID_SHIRT, PANTS, MOUTH

FBW = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 58, index=1)
MOM_SHIRT = (226, 186, 214); MOM_HAIR = (104, 82, 74)
SKY_T = (196, 220, 240); SKY_B = (240, 236, 226); GROUND = (226, 214, 190); SUN = (252, 214, 120)
WALL = (236, 214, 196); WALL_D = (214, 190, 172); DOOR_IN = (110, 104, 130)


def sneeze_k(t, t0, dur=0.9):
    """0→1→0 재채기 곡선."""
    if t < t0 or t > t0+dur: return 0.0
    u = (t-t0)/dur
    return ease(u/0.3) if u < 0.3 else 1-ease((u-0.3)/0.7)


def face3(d, cx, cy, r, sk=0.0, mood='smile', hair=HAIR, long_hair=False):
    cy = cy + 8*sk
    if long_hair:
        d.rounded_rectangle([cx-r*1.08, cy-r*0.9, cx+r*1.08, cy+r*1.05], radius=int(r*0.7), fill=hair)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN)
    d.chord([cx-r-2, cy-r-6, cx+r+2, cy+r*0.38], 180, 360, fill=hair)
    ex = r*0.38; ey = cy+r*0.08; er = r*0.11; w = max(3, int(r*0.08))
    for k, sx in enumerate((cx-ex, cx+ex)):
        if sk > 0.2:   # 꽉 감은 눈 > <
            sg = 1 if k == 0 else -1
            d.line([sx-sg*er*1.3, ey-er*1.1, sx+sg*er*1.1, ey], fill=INK, width=w)
            d.line([sx+sg*er*1.1, ey, sx-sg*er*1.3, ey+er*1.1], fill=INK, width=w)
        else:
            d.ellipse([sx-er, ey-er*1.1, sx+er, ey+er*1.1], fill=INK)
    my = cy+r*0.52
    if sk > 0.2:
        d.ellipse([cx-r*0.2, my-r*0.1, cx+r*0.2, my+r*0.22], fill=MOUTH)
    elif mood == 'wow':
        d.ellipse([cx-r*0.15, my-r*0.06, cx+r*0.15, my+r*0.22], fill=MOUTH)
    else:
        d.arc([cx-r*0.26, my-r*0.16, cx+r*0.26, my+r*0.16], 20, 160, fill=LIP, width=max(3, int(r*0.07)))
    d.ellipse([cx-r*0.70, cy+r*0.30, cx-r*0.46, cy+r*0.46], fill=(250, 206, 196))
    d.ellipse([cx+r*0.46, cy+r*0.30, cx+r*0.70, cy+r*0.46], fill=(250, 206, 196))
    return cx, my


def body(d, cx, gy, s, shirt, head_r, sk=0.0, step=0.0, mood='smile', hair=HAIR, long_hair=False):
    """서 있는/걷는 사람(앞모습). 팔은 몸 옆에 짧게."""
    leg = 130*s; torso = 160*s; hip = gy-leg; sh = hip-torso + 6*s*sk
    for k, dx in enumerate((-30*s, 30*s)):
        lift = max(0, step if k == 0 else -step)*14*s
        d.rounded_rectangle([cx+dx-22*s, hip-10*s, cx+dx+22*s, gy-lift], radius=int(20*s), fill=PANTS)
        d.ellipse([cx+dx-28*s, gy-18*s-lift, cx+dx+28*s, gy+8*s-lift], fill=SKIN)
    d.rounded_rectangle([cx-70*s, sh, cx+70*s, hip+18*s], radius=int(46*s), fill=shirt)
    for dx in (-1, 1):
        x0 = cx+dx*70*s
        d.rounded_rectangle([x0-20*s, sh+18*s, x0+20*s, sh+125*s], radius=int(20*s), fill=shirt)
        d.ellipse([x0-18*s, sh+113*s, x0+18*s, sh+147*s], fill=SKIN)
    hy = sh-head_r+8*s
    mouth = face3(d, cx, hy, head_r, sk, mood, hair, long_hair)
    return hy, head_r, mouth


def puff(im, mouth, t, t0, r0):
    """얼굴 양옆으로 퍼지는 작은 동그라미들(에취 바람). r0: 얼굴 반지름 정도."""
    u = (t-t0)/0.9
    if u < 0 or u > 1: return
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    a = int(230*(1-u)); dist = r0*1.15 + r0*1.1*ease(u)
    for sg in (-1, 1):
        for k, dy in enumerate((-0.35, 0.0, 0.35)):
            x = mouth[0] + sg*(dist + (0 if k == 1 else -r0*0.15))
            y = mouth[1] - r0*0.2 + dy*r0
            rr = r0*(0.17 if k == 1 else 0.13)*(1-0.3*u)
            ld.ellipse([x-rr, y-rr, x+rr, y+rr], fill=(255, 255, 255, a), outline=(180, 198, 228, a), width=3)
    im.paste(Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB'))


def sun(d, cx, cy, r, t, a=1.0, bg=(240, 236, 226)):
    col = mix(bg, SUN, a)
    for k in range(10):
        ang = k*math.pi/5 + t*0.25
        d.line([cx+math.cos(ang)*(r+18), cy+math.sin(ang)*(r+18), cx+math.cos(ang)*(r+48), cy+math.sin(ang)*(r+48)], fill=col, width=12)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=col)


def sky(d, top=SKY_T, bot=SKY_B):
    for yy in range(H): d.line([(0, yy), (W, yy)], fill=mix(top, bot, yy/H))


# ---------------- 장면 1: 유치원 현관을 나오자 에취 ----------------
GY = 940
S1 = int(5.6*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky(d)
    d.text((W/2, 80), '해님 보니까 에취!', font=FBW, fill=TXT, anchor='mm')
    sun(d, 850, 290, 70, t)
    d.rectangle([0, GY-20, W, H], fill=GROUND)
    # 유치원 건물(왼쪽)
    d.rectangle([0, 300, 400, GY-20], fill=WALL)
    d.polygon([(-20, 310), (200, 200), (420, 310)], fill=(232, 170, 150))
    d.rounded_rectangle([110, 520, 330, GY-20], radius=20, fill=DOOR_IN)
    d.rectangle([0, GY-30, 420, GY-16], fill=WALL_D)
    # 아이: 문 안(어두움)에서 밖으로 걸어 나옴
    u = ease(t/1.9); x = 220 + 360*u
    step = math.sin(t*9) if t < 1.9 else 0.0
    sk = max(sneeze_k(t, 2.3), sneeze_k(t, 3.3))
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    hy, hr, mouth = body(ld, x, GY, 1.0, KID_SHIRT, 84, sk=sk, step=step, mood='wow' if t > 4.2 else 'smile')
    dark = max(0, min(1, (330-x)/120))
    if dark > 0:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
        sh.paste((70, 66, 92, int(150*dark)), mask=layer.split()[3])
        layer = Image.alpha_composite(layer, sh)
    im.paste(Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')); d = ImageDraw.Draw(im)
    puff(im, mouth, t, 2.4, 84); puff(im, mouth, t, 3.4, 84)
    lab(im, '에취!', (x+170, hy-hr-40), LT, t, 2.4)
    for k in range(2):
        a = ease((t-4.3-k*0.3)/0.4)
        if a > 0: d.text((x-150-k*55, hy-hr-20-k*40), '?', font=FBW, fill=mix(SKY_B, LM, a), anchor='mm')
    return im


# ---------------- 장면 2: 깜깜하다 갑자기 환해지면 ----------------
S2 = int(11.0*F)
MOM_X, DAD_X, KID_X = 200, 520, 820
T_LIGHT = 1.6
SN = (2.7, 3.8)
def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky(d)
    lt = ease((t-T_LIGHT)/0.45)
    sun(d, 870, 250, 66, t, a=lt, bg=mix(SKY_T, SKY_B, 0.25))
    d.rectangle([0, GY-20, W, H], fill=GROUND)
    dsk = max(sneeze_k(t, SN[0]), sneeze_k(t, SN[1]))
    msk = 0.0
    mhy, mhr, _ = body(d, MOM_X, GY, 1.2, MOM_SHIRT, 70, sk=msk, hair=MOM_HAIR, long_hair=True,
                      mood='wow' if SN[0]+0.3 < t < 6.0 else 'smile')
    dhy, dhr, dm = body(d, DAD_X, GY, 1.28, DAD_SHIRT, 74, sk=dsk)
    khy, khr, km = body(d, KID_X, GY, 0.95, KID_SHIRT, 80, sk=dsk)
    # 어두운 덮개: 처음엔 깜깜, 갑자기 걷힘
    if lt < 1:
        ov = Image.new('RGBA', im.size, (64, 60, 88, int(170*(1-lt))))
        im.paste(Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '깜깜하다가 갑자기 환하면?', font=FBW, fill=mix((236, 232, 246), TXT, lt), anchor='mm')
    for s0 in SN:
        puff(im, dm, t, s0+0.1, 74*1.0); puff(im, km, t, s0+0.1, 80)
    lab(im, '갑자기 환하게', (700, 400), LT, t, T_LIGHT+0.2, SN[0]+0.2)
    lab(im, '엄마는 멀쩡', (MOM_X+30, mhy-mhr-60), LM, t, 5.2)
    lab(im, '아빠 닮았네', ((DAD_X+KID_X)/2, dhy-dhr-60), LG, t, 5.8)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/sneeze_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('sneeze', s1, S1, s2, S2, out,
              preview=[(s1, int(2.75*F), S1), (s2, int(1.0*F), S2), (s2, int(3.0*F), S2), (s2, int(10.5*F), S2)])
