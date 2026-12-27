"""물 받으니까 병이 노래해!(12/28): 상황(저녁 목욕, 수도꼭지 아래 병에 물 받으며 "쪼로롱?") →
답(물이 차오를수록 병 속 빈 공기가 짧아짐. 옆의 실로폰 막대 중 빈 공기 길이와 같은 막대가 차례로 '띵' — 길면 낮게, 짧으면 높게).
사용: python3 example_bottle_song_v5.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
import numpy as np
import vid
from vid import *
from example_seashell_sound_v5 import face, lab

FBW = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 58, index=1)
LT = (232, 150, 120); LM = (140, 160, 210); LG = (130, 176, 146)
TILE = (228, 236, 244); TILE_L = (212, 222, 234)
TUB = (252, 252, 255); TUB_D = (214, 218, 232)
METAL = (196, 200, 214); METAL_D = (160, 166, 184)
WATER = (170, 206, 236); WATER_D = (140, 182, 222); STREAM = (186, 216, 242)
GLASS = (236, 242, 250); GLASS_D = (176, 190, 214); AIR = (255, 244, 214)
BARS = [(240, 160, 150), (246, 198, 130), (240, 224, 140), (160, 206, 170), (150, 180, 226)]


def wall(d):
    d.rectangle([0, 0, W, H], fill=TILE)
    for x in range(0, W, 120): d.line([x, 0, x, H], fill=TILE_L, width=3)
    for y in range(0, H, 120): d.line([0, y, W, y], fill=TILE_L, width=3)


def tap(d, x, y, s=1.0):
    """벽에서 나온 수도꼭지. (x,y)=물 나오는 입구."""
    d.rounded_rectangle([x-110*s, y-70*s, x+20*s, y-36*s], radius=int(16*s), fill=METAL)
    d.rounded_rectangle([x-24*s, y-60*s, x+24*s, y+4*s], radius=int(14*s), fill=METAL, outline=METAL_D, width=3)
    d.rounded_rectangle([x-70*s, y-110*s, x-30*s, y-66*s], radius=int(10*s), fill=METAL_D)


def stream(im, x, y0, y1, t, w=16):
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([x-w/2, y0, x+w/2, y1], radius=int(w/2), fill=STREAM+(230,))
    for k in range(4):   # 흘러내리는 반짝임
        u = (t*1.6+k/4) % 1; yy = y0+(y1-y0)*u
        ld.ellipse([x-4, yy-10, x+4, yy+10], fill=(255, 255, 255, 200))
    im.paste(Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB'))


def bottle(im, x0, top, x1, bot, level, t, glow=0.0, neck=0.30):
    """곧은 플라스틱 병. level=물 높이(y). 빈 공기 부분은 노란빛."""
    d = ImageDraw.Draw(im)
    nw = (x1-x0)*neck; cx = (x0+x1)/2; sh = top+60
    # 몸통 + 목
    d.rounded_rectangle([x0, sh, x1, bot], radius=34, fill=GLASS, outline=GLASS_D, width=6)
    d.rectangle([cx-nw/2, top, cx+nw/2, sh+20], fill=GLASS)
    d.line([cx-nw/2, top, cx-nw/2, sh+6], fill=GLASS_D, width=6); d.line([cx+nw/2, top, cx+nw/2, sh+6], fill=GLASS_D, width=6)
    d.line([x0+20, sh+4, cx-nw/2, sh+4], fill=GLASS_D, width=6); d.line([cx+nw/2, sh+4, x1-20, sh+4], fill=GLASS_D, width=6)
    # 빈 공기(물 위)
    if glow > 0:
        layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        a = int(200*glow)
        ld.rectangle([x0+8, max(sh+10, top), x1-8, level], fill=AIR+(a,))
        ld.rectangle([cx-nw/2+6, top+4, cx+nw/2-6, sh+12], fill=AIR+(a,))
        # 떨리는 공기: 부드러운 물결선 몇 줄
        span = level-top
        for k in range(3):
            yy = top+span*(0.25+0.25*k)
            if yy < sh+16: continue
            pts = [(xx, yy+6*math.sin(xx/18+t*9+k)) for xx in range(int(x0+24), int(x1-24), 6)]
            ld.line(pts, fill=(236, 190, 120, int(220*glow)), width=4)
        im.paste(Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')); d = ImageDraw.Draw(im)
    # 물
    if level < bot-8:
        d.rounded_rectangle([x0+8, level, x1-8, bot-8], radius=min(26, int((bot-8-level)/2)), fill=WATER)
        if bot-30 > level: d.rectangle([x0+8, level, x1-8, min(bot-30, level+30)], fill=WATER)
        for k in range(3):
            bx = x0+40+((k*97+t*60) % (x1-x0-80)); by = level+12+((k*53) % 40)
            if by < bot-20: d.ellipse([bx-8, by-8, bx+8, by+8], outline=(255, 255, 255), width=3)
        pts = [(xx, level+4*math.sin(xx/22+t*6)) for xx in range(int(x0+10), int(x1-10), 6)]
        d.line(pts, fill=WATER_D, width=5)


# ---------------- 장면 1: 저녁 목욕, 병에 물 받기 ----------------
S1 = int(3.5*F)
def s1(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    wall(d)
    d.text((W/2, 80), '병이 노래해!', font=FBW, fill=TXT, anchor='mm')
    TX, TY = 300, 360
    tap(d, TX, TY)
    # 아이(욕조 속, 머리와 어깨만)
    d.rounded_rectangle([520, 700, 860, 900], radius=90, fill=SKIN)
    face(d, 690, 560, 128, 'wow' if t > 1.2 else 'listen')
    # 욕조
    d.rounded_rectangle([60, 760, 1020, 1120], radius=70, fill=TUB, outline=TUB_D, width=6)
    for bx, by, r in [(560, 770, 40), (640, 760, 34), (760, 772, 44), (850, 764, 30), (470, 778, 28)]:
        d.ellipse([bx-r, by-r, bx+r, by+r], fill=(255, 255, 255), outline=(222, 230, 244), width=3)
    # 병: 욕조 가장자리 위, 수도꼭지 아래
    lv = 740-170*ease(t/3.5)
    bottle(im, 240, 520, 360, 760, lv, t, glow=0)
    stream(im, TX, TY+4, lv, t, w=14)
    lab(im, '쪼로롱?', (620, 330), LT, t, 1.0)
    return im


# ---------------- 장면 2: 빈 공기 = 실로폰 막대 ----------------
S2 = int(14.5*F)
BX0, BX1, BTOP, BBOT = 120, 380, 250, 900
FILL0, FILL1 = 1.6, 9.6
LV0, LV1 = 880, 400
BAR_X = [520, 610, 700, 790, 880]
BAR_LEN = [560, 450, 345, 250, 172]   # = 빈 공기 길이(BTOP~수면)일 때 불 켜짐


def level(t):
    return LV0+(LV1-LV0)*ease((t-FILL0)/(FILL1-FILL0))


def air_len(t): return level(t)-BTOP


def bar_time(k):
    """빈 공기 길이가 BAR_LEN[k]이 되는 시각."""
    target = BTOP+BAR_LEN[k]
    lo, hi = FILL0, FILL1
    for _ in range(40):
        mid = (lo+hi)/2
        if level(mid) > target: lo = mid
        else: hi = mid
    return (lo+hi)/2


BT = [bar_time(k) for k in range(5)]


def s2(i, n):
    t = i/F; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    wall(d)
    d.text((W/2, 80), '빈 공기가 노래해요', font=FBW, fill=TXT, anchor='mm')
    d.rectangle([0, 900, W, H], fill=TUB); d.line([0, 900, W, 900], fill=TUB_D, width=6)
    TX = (BX0+BX1)/2
    tap(d, TX, 200, 0.9)
    lv = level(t); pour = FILL0-0.6 < t < FILL1+0.2
    glow = ease((t-0.4)/0.8)
    bottle(im, BX0, BTOP, BX1, BBOT, lv, t, glow=glow)
    if pour: stream(im, TX, 204, lv, t, w=16)
    d = ImageDraw.Draw(im)
    # 빈 공기 길이 표시(병 옆 세로 괄호)
    gx = BX1+34
    d.line([gx, BTOP, gx, lv], fill=LT, width=6)
    d.line([gx-12, BTOP, gx+12, BTOP], fill=LT, width=6); d.line([gx-12, lv, gx+12, lv], fill=LT, width=6)
    # 실로폰: 받침 + 세운 막대
    d.rounded_rectangle([470, BTOP-34, 940, BTOP+4], radius=18, fill=(200, 176, 150))
    for k, (x, L) in enumerate(zip(BAR_X, BAR_LEN)):
        on = 0.0
        if t >= BT[k]:
            on = max(0.35, 1-0.65*ease((t-BT[k])/1.2))
            if k == 4: on = max(on, 0.8)
        col = BARS[k]
        y0 = BTOP; y1 = BTOP+L
        if on > 0.4:
            layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
            ld.rounded_rectangle([x-46, y0, x+46, y1+16], radius=30, fill=(255, 240, 200, int(170*on)))
            im.paste(Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')); d = ImageDraw.Draw(im)
        d.rounded_rectangle([x-30, y0, x+30, y1], radius=16, fill=col if on > 0 else mix(col, (236, 234, 242), 0.45))
        d.ellipse([x-8, y0+18, x+8, y0+34], fill=(255, 255, 255)); d.ellipse([x-8, y1-34, x+8, y1-18], fill=(255, 255, 255))
        # 음표 '♪' 대신 작은 반짝임
        u = (t-BT[k])/1.0
        if 0 <= u <= 1:
            a = math.sin(math.pi*u); r = 10+14*u
            d.ellipse([x-r, y1+40+30*u-r, x+r, y1+40+30*u+r], outline=mix((236, 234, 242), LT, a), width=5)
    # 지금 빈 공기와 같은 높이: 점선
    if FILL0 < t < FILL1+0.5:
        for xx in range(gx+20, 960, 26): d.line([xx, lv, xx+12, lv], fill=mix(TILE, LT, 0.7), width=4)
    lab(im, '빈 공기', (250, 470), LT, t, 0.9, FILL0+2.4)
    lab(im, '길면 낮게', (600, 890), LM, t, BT[0]-0.2, BT[2])
    lab(im, '짧으면 높게', (930, 548), LG, t, BT[4]-0.1)
    return im


NOTES = [262, 330, 392, 523, 659]


def sounds(total, sr):
    n = int(total*sr); tt = np.arange(n)/sr; y = np.zeros(n)
    t1 = S1/F; off = t1-1.0
    # 물 받는 소리: 부드러운 노이즈 + 올라가는 울림
    rng = np.random.default_rng(5); x = rng.standard_normal(n)
    k = 30; x = np.convolve(x, np.ones(k)/k, 'same'); x /= np.max(np.abs(x))+1e-9
    def tone(t0, t1_, f0, f1, amp):
        m = (tt >= t0) & (tt < t1_)
        if not m.any(): return
        u = (tt[m]-t0)/(t1_-t0)
        f = f0*(f1/f0)**u
        ph = 2*np.pi*np.cumsum(f)/sr
        e = np.minimum(1, np.minimum((tt[m]-t0)/0.3, (t1_-tt[m])/0.3))
        y[m] += amp*e*np.sin(ph)*(0.7+0.3*np.sin(2*np.pi*7*tt[m]))
        y[m] += 0.05*e*x[m]
    tone(0.0, t1-0.2, 230, 300, 0.07)
    tone(off+FILL0, off+FILL1, 230, 720, 0.08)
    # 실로폰 '띵'
    for k, f in enumerate(NOTES):
        t0 = off+BT[k]; m = (tt >= t0) & (tt < t0+1.6)
        u = tt[m]-t0
        y[m] += 0.20*np.exp(-u*3.2)*(np.sin(2*np.pi*f*u)+0.3*np.sin(2*np.pi*f*4*u)*np.exp(-u*8))
    y[-int(sr*0.6):] *= np.linspace(1, 0, int(sr*0.6))
    return y


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/bottle_preview.png'
    vid.preview_path = lambda name: pv
    vid.build('bottle', s1, S1, s2, S2, out, sounds=sounds,
              preview=[(s1, int(2.4*F), S1), (s2, int(2.4*F), S2), (s2, int(6.5*F), S2), (s2, int(13.5*F), S2)])
