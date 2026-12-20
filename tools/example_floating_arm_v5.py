"""내 팔이 혼자 올라가!(12/21): 상황(자기 전 방, 아이 팔이 혼자 스르륵 → 아빠랑 둘 다 깜짝)
→ 답(벽을 꾹 미는 동안 어깨에 불이 켜짐 → 벽에서 나와 힘을 빼면 꺼짐 → 조금 있다 혼자 또 켜지고, 막는 벽이 없으니 팔이 둥실). 반대쪽 팔은 불이 없어서 가만히.
사용: python3 example_floating_arm_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import vid
from vid import *
from example_yawn_catch_v5 import lab, face, stander, FBW, LT, LM, LG, KID_SHIRT, DAD_SHIRT, PANTS

WALLC = (236, 230, 242); FLOORC = (222, 212, 198); BLOCK = (190, 200, 226); BLOCK_D = (168, 180, 212)
GLOW = (240, 140, 100)


def arm(d, sx, sy, s, deg, shirt, side):
    """어깨에서 deg도(0=아래, 90=옆)로 편 팔. 길이는 늘 같음."""
    a = math.radians(deg); L = 122*s; w = 42*s
    ex, ey = sx+side*math.sin(a)*L, sy+math.cos(a)*L
    d.line([sx, sy, ex, ey], fill=shirt, width=int(w))
    for p in ((sx, sy), (ex, ey)): d.ellipse([p[0]-w/2, p[1]-w/2, p[0]+w/2, p[1]+w/2], fill=shirt)
    hx, hy = sx+side*math.sin(a)*(L+20*s), sy+math.cos(a)*(L+20*s); r = 20*s
    d.ellipse([hx-r, hy-r, hx+r, hy+r], fill=SKIN)
    return hx, hy


def kid(im, cx, gy, s, r, deg, glow=0.0, mood='smile', lean=0):
    """서 있는 아이. 화면 오른쪽 팔만 deg로 움직임. glow: 그 어깨의 불(0~1)."""
    d = ImageDraw.Draw(im)
    leg = 130*s; torso = 170*s; hip = gy-leg; sh = hip-torso
    for dx in (-30*s, 30*s):
        d.rounded_rectangle([cx+dx-22*s, hip-10*s, cx+dx+22*s, gy], radius=int(20*s), fill=PANTS)
        d.ellipse([cx+dx-28*s, gy-18*s, cx+dx+28*s, gy+8*s], fill=SKIN)
    sy = sh+38*s
    arm(d, cx-64*s+lean, sy, s, 8, mix(KID_SHIRT, INK, 0.08), -1)
    d.rounded_rectangle([cx-72*s, sh, cx+72*s, hip+18*s], radius=int(46*s), fill=KID_SHIRT)
    sx = cx+60*s+lean
    hx, hy = arm(d, sx, sy, s, deg, mix(KID_SHIRT, INK, 0.08), 1)
    face(d, cx+lean, sh-r+8*s, r, 0, mood)
    if glow > 0:
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
        for k in range(8, 0, -1):
            R = 8*s*k; g.ellipse([sx-R, sy-R, sx+R, sy+R], fill=GLOW+(int(255*glow*(0.10+0.085*(8-k))),))
        im.paste(Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB'))
    return hx, hy, sx, sy


def room(d, gy, dark=0):
    d.rectangle([0, 0, W, gy-60], fill=WALLC); d.rectangle([0, gy-60, W, H], fill=FLOORC)


# ---------------- 장면 1: 자기 전, 팔이 혼자 스르륵 ----------------
S1 = int(4.0*F); GY1 = 930
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); room(d, GY1)
    d.rounded_rectangle([60, 190, 270, 390], radius=30, fill=(120, 130, 180))
    d.ellipse([140, 230, 220, 310], fill=(250, 236, 180)); d.ellipse([164, 220, 236, 296], fill=(120, 130, 180))
    stander(d, 800, GY1-10, 1.25, 0, DAD_SHIRT, 92, mood='wow' if t > 2.2 else 'smile')
    deg = 8+72*ease((t-0.7)/2.2)
    kid(im, 370, GY1, 1.05, 82, deg, 0, mood='wow' if t > 1.5 else 'smile')
    d = ImageDraw.Draw(im)
    d.text((W/2, 90), '내 팔이 혼자 올라가!', font=FBW, fill=TXT, anchor='mm')
    return im


# ---------------- 장면 2: 벽을 꾹 → 벽에서 나와도 어깨는 아직 영차 → 둥실 ----------------
S2 = int(14.5*F); GY2 = 960; SC = 1.6; RK = 122
WX = 800                     # 벽 앞면 x
PUSH = 24                    # 미는 동안 팔 각도
T_PUSH, T_STEP, T_ON, T_UP = 0.8, 4.2, 6.6, 7.1
X0 = WX-60*SC-math.sin(math.radians(PUSH))*142*SC-20*SC   # 손등이 벽에 닿는 자리
X1 = 325
def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); room(d, GY2)
    # 벽(블록)
    away = ease((t-T_STEP)/1.3)
    d.rectangle([WX, 0, W, H], fill=BLOCK)
    for k, y in enumerate(range(0, H, 120)):
        d.line([WX, y, W, y], fill=BLOCK_D, width=6)
        for x in range(WX+(70 if k % 2 else 140), W, 140): d.line([x, y, x, y+120], fill=BLOCK_D, width=6)
    d.line([WX, 0, WX, H], fill=BLOCK_D, width=8)
    cx = X0+(X1-X0)*away
    pushing = ease((t-T_PUSH)/0.6)*(1-ease((t-T_STEP)/0.4))
    pulse = 0.82+0.18*math.sin(t*2*math.pi*0.9)
    # 힘을 빼면 불이 꺼졌다가, 조금 있다 혼자 다시 켜짐
    glow = (ease((t-T_PUSH)/0.8)*(1-ease((t-T_STEP)/0.6)) + ease((t-T_ON)/0.7))*pulse
    up = ease((t-T_UP)/3.2)
    deg = PUSH + (10-PUSH)*away + (86-10)*up
    hx, hy, sx, sy = kid(im, cx, GY2, SC, RK, deg, glow,
                         mood='flat' if pushing > 0.5 else ('wow' if up > 0.2 else 'smile'), lean=0)
    d = ImageDraw.Draw(im)
    # 벽에 닿은 자리: 꾹 표시(짧은 선)
    if pushing > 0:
        for a in (-40, 0, 40):
            ra = math.radians(a); p = 0.5+0.5*math.sin(t*2*math.pi*0.9)
            r0 = 26+8*p; r1 = r0+26
            d.line([WX+16+r0*math.cos(ra), hy+r0*math.sin(ra), WX+16+r1*math.cos(ra), hy+r1*math.sin(ra)], fill=mix(BLOCK, GLOW, pushing), width=9)
    # 떠오르는 자국: 손 아래 옅은 호
    if 0.08 < up:
        R = 166*SC; a1 = 90-10-4; a0 = 90-deg+12
        if a1 > a0: d.arc([sx-R, sy-R, sx+R, sy+R], a0, a1, fill=(214, 204, 226), width=9)
    lab(im, '꾹~ 1분', (930, hy-130), LT, t, 1.3, T_STEP)
    lab(im, '힘 쭉~ 빼기', (X1+60*SC+205, sy+130), LM, t, T_STEP+0.9, T_UP-0.1)
    lab(im, '팔이 또 영차!', (X1+60*SC+205, sy-130), LT, t, T_ON+0.3)
    lab(im, '둥실', (hx+10, hy+110), LG, t, T_UP+2.9)
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/floating_arm_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('floatingarm', s1, S1, s2, S2, out,
              preview=[(s1, int(3.0*F), S1), (s2, int(3.0*F), S2), (s2, int(6.2*F), S2), (s2, int(13.0*F), S2)])
