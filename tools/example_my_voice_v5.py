"""이거 내 목소리 아니야!(12/29): 상황(차 뒷자리, 휴대폰 속 발표회 영상에서 내 목소리가 나오자 "내 목소리?") →
답(내가 '아~' 하면 소리가 두 길로 귀에 옴: 입 밖 공기를 타는 주황 동그라미(바람 길) + 머리 안을 퍼지는 파란 물결(뼈 길).
옆의 휴대폰에는 주황 동그라미만 닿음 → 녹음엔 바람 길만).
사용: python3 example_my_voice_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import numpy as np
import vid
from vid import *
from example_seashell_sound_v5 import face, lab, KID_SHIRT, HAIR

FBW = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 58, index=1)
LT = (232, 150, 120); LM = (140, 160, 210); LG = (130, 176, 146)
SEAT = (206, 196, 222); SEAT_D = (186, 176, 206); WIN = (214, 232, 244)
PHONE = (92, 90, 110); SCREEN = (236, 242, 250)
AIRC = (232, 150, 120); BONE = (116, 142, 222)


def comp(im, layer):
    im.paste(Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB'))


def ears(d, cx, cy, r):
    for s in (-1, 1):
        ex = cx+s*r*0.98
        d.ellipse([ex-r*0.17, cy-r*0.05, ex+r*0.17, cy+r*0.36], fill=SKIN)
        d.arc([ex-r*0.10, cy+r*0.03, ex+r*0.10, cy+r*0.28], 90 if s < 0 else 270, 270 if s < 0 else 90, fill=(230, 196, 172), width=5)


def kid(d, cx, cy, r, mood):
    by = cy+r*0.85
    d.rounded_rectangle([cx-r*1.05, by, cx+r*1.05, by+r*2.2], radius=int(r*0.6), fill=KID_SHIRT)
    ears(d, cx, cy, r)
    face(d, cx, cy, r, mood)


def phone(d, x, y, s=1.0, mini_kid=False, wave=0.0, t=0.0):
    w, h = 150*s, 270*s
    d.rounded_rectangle([x-w/2, y-h/2, x+w/2, y+h/2], radius=int(26*s), fill=PHONE)
    d.rounded_rectangle([x-w/2+12*s, y-h/2+26*s, x+w/2-12*s, y+h/2-26*s], radius=int(12*s), fill=SCREEN)
    if mini_kid:
        r = 34*s
        d.rounded_rectangle([x-r*1.05, y+r*0.85, x+r*1.05, y+h/2-28*s], radius=int(r*0.5), fill=KID_SHIRT)
        face(d, x, y, r, 'smile')
    if wave > 0:
        col = mix(SCREEN, AIRC, wave)
        pts = [(xx, y+10*s*math.sin((xx-x)/(9*s)+t*10)) for xx in range(int(x-w/2+22*s), int(x+w/2-22*s), 3)]
        d.line(pts, fill=col, width=max(3, int(5*s)))


# ---------------- 장면 1: 차 뒷자리, 휴대폰 속 내 목소리 ----------------
S1 = int(3.5*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.rounded_rectangle([80, 150, 1000, 470], radius=60, fill=WIN)
    for k in range(3):   # 창밖 지나가는 나무(천천히)
        x = (1100-((t*120+k*360) % 1200))
        d.rectangle([x-8, 360, x+8, 470], fill=BROWN); d.ellipse([x-55, 250, x+55, 370], fill=GREEN)
    d.rounded_rectangle([60, 470, 1020, 1120], radius=80, fill=SEAT, outline=SEAT_D, width=6)
    d.text((W/2, 80), '누가 내 흉내 냈어?', font=FBW, fill=TXT, anchor='mm')
    kid(d, 640, 620, 150, 'wow' if t > 1.3 else 'listen')
    # 휴대폰(아빠가 앞에서 내밀어 준 것처럼 왼쪽 아래)
    phone(d, 280, 720, 1.1, mini_kid=True)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    for k in range(3):
        u = ((t*0.8+k/3) % 1)
        r = 60+180*u; a = int(200*math.sin(math.pi*u))
        ld.arc([280-r, 640-r, 280+r, 640+r], -40, 40, fill=AIRC+(a,), width=8)
    comp(im, lay)
    lab(im, '내 목소리?', (640, 380), LT, t, 1.4)
    return im


# ---------------- 장면 2: 두 길 ----------------
S2 = int(14.5*F)
CX, CY, R = 400, 560, 210
MX, MY = CX, CY+R*0.55          # 입
PX, PY = 880, 600               # 휴대폰
T_AIR, T_BONE, T_PHONE = 1.0, 4.6, 8.4


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.text((W/2, 80), '내 목소리는 두 길로 와요', font=FBW, fill=TXT, anchor='mm')
    talking = t > 0.6
    kid(d, CX, CY, R, 'wow' if talking else 'smile')
    # 휴대폰은 T_PHONE부터 스르르
    pa = ease((t-(T_PHONE-1.2))/1.0)
    head = Image.new('L', im.size, 0); ImageDraw.Draw(head).ellipse([CX-R, CY-R, CX+R, CY+R], fill=255)
    # 바람 길: 입에서 공기로 퍼지는 주황 동그라미(머리 밖에만)
    if t > T_AIR:
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for k in range(4):
            u = ((t-T_AIR)*0.32+k/4) % 1
            if (t-T_AIR)*0.32 < k/4: continue
            r = 40+560*u; a = int(210*(1-u)**0.8*min(1, (t-T_AIR)/0.6))
            ld.ellipse([MX-r, MY-r, MX+r, MY+r], outline=AIRC+(a,), width=9)
        hole = Image.new('RGBA', im.size, (0, 0, 0, 0))
        lay = Image.composite(hole, lay, head)
        comp(im, lay)
    # 뼈 길: 머리 안에서 퍼지는 파란 물결(머리 밖으로 안 나감)
    ba = ease((t-T_BONE)/0.8)
    if ba > 0:
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for k in range(3):
            u = ((t-T_BONE)*0.45+k/3) % 1
            r = 50+200*u; a = int(235*ba*(1-0.7*u))
            ld.ellipse([MX-r, MY-r, MX+r, MY+r], outline=BONE+(a,), width=18)
        empty = Image.new('RGBA', im.size, (0, 0, 0, 0))
        lay = Image.composite(lay, empty, head)
        comp(im, lay)
        d = ImageDraw.Draw(im)
        # 귀가 파랗게 반짝
        for s in (-1, 1):
            ex = CX+s*R*0.98
            g = 0.5+0.5*math.sin(t*5)
            d.ellipse([ex-R*0.21, CY-R*0.09, ex+R*0.21, CY+R*0.40], outline=mix(BG, BONE, ba*(0.5+0.4*g)), width=6)
    d = ImageDraw.Draw(im)
    if pa > 0:
        # 휴대폰: 주황만 닿아 화면에 주황 물결
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
        tmp = Image.new('RGB', im.size, BG); td = ImageDraw.Draw(tmp)
        phone(td, PX, PY, 1.0, wave=ease((t-T_PHONE)/0.8), t=t)
        mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).rounded_rectangle([PX-80, PY-140, PX+80, PY+140], radius=28, fill=int(255*pa))
        im.paste(tmp, (0, 0), mask); d = ImageDraw.Draw(im)
    lab(im, '바람 길', (150, 300), LT, t, T_AIR+1.0)
    lab(im, '뼈 길', (CX, CY-R-70), LM, t, T_BONE+0.9)
    lab(im, '바람 길만', (PX, PY+215), LT, t, T_PHONE+0.6)
    return im


def sounds(total, sr):
    n = int(total*sr); tt = np.arange(n)/sr; y = np.zeros(n)
    off = S1/F-1.0
    def hum(t0, t1, harm, amp):
        m = (tt >= t0) & (tt < t1)
        if not m.any(): return
        u = tt[m]; e = np.minimum(1, np.minimum((u-t0)/0.4, (t1-u)/0.4))
        f0 = 220
        s = sum(a*np.sin(2*np.pi*f0*h*u) for h, a in harm)
        y[m] += amp*e*s
    # 장면 1: 휴대폰 속 가는 목소리(높은 배음 위주)
    hum(0.2, S1/F-0.4, [(1, 0.25), (2, 0.5), (3, 0.4), (4, 0.25)], 0.06)
    # 장면 2: 말할 때 내가 듣는 굵은 목소리(낮은 소리 더함)
    hum(off+T_BONE, off+T_PHONE-0.4, [(0.5, 0.7), (1, 0.8), (2, 0.35), (3, 0.15)], 0.07)
    # 휴대폰이 담은 가는 목소리
    hum(off+T_PHONE+0.4, off+T_PHONE+3.4, [(1, 0.25), (2, 0.5), (3, 0.4), (4, 0.25)], 0.06)
    y[-int(sr*0.6):] *= np.linspace(1, 0, int(sr*0.6))
    return y


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/my_voice_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('my_voice', s1, S1, s2, S2, out, sounds=sounds,
              preview=[(s1, int(2.6*F), S1), (s2, int(3.5*F), S2), (s2, int(7.5*F), S2), (s2, int(13.5*F), S2)])
