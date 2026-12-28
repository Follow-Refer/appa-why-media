"""appa say: "Let's fold the laundry."(거실, 마른 빨래 개기). 한 장면 안에서만:
거실 바닥에 마른 빨래 더미. 아빠와 첫째가 더미 뒤에 앉아 있고, 아기는 오른쪽 매트에 누워 본다.
아빠가 말한다(천천히 한 번, 보통 속도로 한 번). 아빠는 수건을 반으로, 또 반으로 개서 왼쪽 개킨 더미에 얹고,
첫째는 양말 두 짝을 짝 맞춰 붙인다. 다 하면 아빠가 한 번 더. 아이 목소리는 합성하지 않는다.
마지막 3초 이상 멈춤. 팔은 몸 크기에 맞게 짧게.
사용: python3 example_say_fold_the_laundry_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face
import say
say.FEN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 76, index=1)  # 긴 문장이라 카드 글씨를 조금 줄임

SKIN = (250, 226, 200); WALL = (236, 232, 244); FLOOR = (232, 214, 190); FLOOR_D = (220, 200, 174)
WINDOW = (214, 232, 244); MAT = (214, 236, 220); MAT_D = (196, 222, 204)
DAD_SHIRT = (160, 190, 170); DAD_D = (140, 172, 152); KID_SHIRT = (246, 200, 150); KID_D = (234, 184, 132)
BABY = (232, 200, 210); BLANK = (250, 246, 236)
TOWEL = (190, 206, 240); TOWEL_D = (168, 186, 226); SOCK = (244, 190, 196); SOCK_D = (226, 168, 176)
CLOTHES = [(246, 226, 190), (200, 226, 206), (236, 214, 240), (252, 240, 214), (214, 226, 246)]

EN, KO = "Let's fold the laundry.", '빨래 개자.'
T_SLOW, T_NORM = 2.2, 4.8
F0, F1 = 7.0, 9.4           # 수건 개기
P0, P1 = 8.4, 10.4          # 양말 짝 맞추기
T_AGAIN = 10.9
TOTAL = 15.4
DX, KX = 330, 650


def lerp(a, b, k): return a+(b-a)*k


def arm(d, x0, y0, x1, y1, c, w=40):
    d.line([x0, y0, x1, y1], fill=c, width=w)
    for x, y in ((x0, y0), (x1, y1)): d.ellipse([x-w/2, y-w/2, x+w/2, y+w/2], fill=c)


def hand(d, x, y, r=20): d.ellipse([x-r, y-r, x+r, y+r], fill=SKIN)


def bg(d):
    d.rectangle([0, 0, W, 640], fill=WALL)
    d.rounded_rectangle([700, 380, 1000, 600], radius=20, fill=WINDOW, outline=(255, 255, 255), width=12)
    d.line([850, 380, 850, 600], fill=(255, 255, 255), width=10)
    d.rectangle([0, 640, W, H], fill=FLOOR)
    for y in (720, 820, 940): d.line([0, y, W, y], fill=FLOOR_D, width=3)


def pile(d):
    # 가운데 아래 마른 빨래 더미(둥근 옷 덩어리)
    blobs = [(330, 900, 120, 60, 0), (460, 880, 110, 56, 1), (560, 920, 120, 58, 2), (410, 950, 130, 52, 3),
             (520, 980, 120, 46, 4), (300, 975, 100, 44, 2)]
    for x, y, rx, ry, c in blobs:
        d.ellipse([x-rx, y-ry, x+rx, y+ry], fill=CLOTHES[c], outline=(226, 214, 200), width=3)


def stack(d, n):
    # 왼쪽 개킨 더미: n장
    for i in range(n):
        y = 1010-i*30
        d.rounded_rectangle([60, y-28, 200, y], radius=10, fill=[CLOTHES[0], CLOTHES[2], TOWEL][min(i, 2)], outline=(222, 212, 200), width=3)


def towel(d, t):
    """수건: 반으로 → 또 반으로 → 개킨 더미로. 손 위치 반환."""
    k = (t-F0)/(F1-F0)
    if k < 0:
        w, h, x, y = 260, 150, 380, 790
    elif k < 0.35:
        q = ease(k/0.35); w, h, x, y = 260, lerp(150, 75, q), 380, lerp(790, 828, q)
    elif k < 0.7:
        q = ease((k-0.35)/0.35); w, h, x, y = lerp(260, 140, q), 75, lerp(380, 320, q), 828
    elif k < 1:
        q = ease((k-0.7)/0.3); w, h, x, y = 140, lerp(75, 28, q), lerp(320, 130, q), lerp(828, 976-14, q)
    else:
        return None
    d.rounded_rectangle([x-w/2, y-h/2, x+w/2, y+h/2], radius=12, fill=TOWEL, outline=TOWEL_D, width=4)
    if 0 <= k < 1: d.line([x-w/2+10, y, x+w/2-10, y], fill=TOWEL_D, width=3)
    return (x-w/2+16, y-h/2+8), (x+w/2-16, y-h/2+8)


def sock(d, x, y, flip):
    s = -1 if flip else 1
    d.rounded_rectangle([x-22, y-60, x+22, y+10], radius=18, fill=SOCK, outline=SOCK_D, width=3)
    d.ellipse([x-22+s*4, y-8, x+22+s*26, y+26], fill=SOCK, outline=SOCK_D, width=3)
    d.rounded_rectangle([x-22, y-62, x+22, y-46], radius=8, fill=SOCK_D)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    bg(d)
    d.text((W/2, 64), '거실, 마른 빨래 앞에서', font=FTI, fill=TXT, anchor='mm')
    sway = 4*math.sin(t*1.5) if t < TOTAL-3.2 else 4*math.sin((TOTAL-3.2)*1.5)

    # 아기 매트(오른쪽 아래)
    d.rounded_rectangle([770, 820, 1060, 1060], radius=40, fill=MAT, outline=MAT_D, width=6)
    d.rounded_rectangle([850, 900, 1020, 1010], radius=50, fill=BLANK)
    face(d, 830, 950, 46, 0, 'wow' if F0 < t < P1 else 'smile', baby=True)
    kick = 8*math.sin(t*3)
    d.ellipse([996, 920+kick, 1028, 952+kick], fill=BABY); d.ellipse([996, 958-kick, 1028, 990-kick], fill=BABY)

    # 아빠(앉아서 상체만)
    d.rounded_rectangle([DX-120, 640, DX+120, 860], radius=70, fill=DAD_SHIRT)
    face(d, DX, 560+sway*0.5, 96, 0, 'smile')
    # 첫째
    d.rounded_rectangle([KX-86, 700, KX+86, 870], radius=56, fill=KID_SHIRT)
    kid_mood = 'wow' if P1-0.3 < t < P1+1.2 else 'smile'
    face(d, KX, 632-sway*0.5, 78, 0, kid_mood)

    pile(d)
    n_stack = 2 if t < F1 else 3
    stack(d, n_stack)

    # 아빠 손: 수건 위쪽 두 모서리 / 다 갠 뒤엔 무릎 앞
    hs = towel(d, t)
    if hs is None: hs = ((DX-70, 840), (DX+70, 840))
    (lx, ly), (rx, ry) = hs
    arm(d, DX-96, 720, lerp(DX-96, lx, 0.6), lerp(720, ly, 0.6), DAD_D); hand(d, lx, ly)
    arm(d, DX+96, 720, lerp(DX+96, rx, 0.6), lerp(720, ry, 0.6), DAD_D); hand(d, rx, ry)

    # 첫째 양말: 떨어져 있다가 짝 맞춰 나란히
    q = ease((t-P0)/(P1-P0))
    s1x, s2x = lerp(560, 624, q), lerp(744, 682, q)
    sy = 912 - 20*math.sin(math.pi*q)
    sock(d, s1x, sy, False); sock(d, s2x, sy, True)
    arm(d, KX-70, 760, lerp(KX-70, s1x, 0.6), lerp(760, sy-40, 0.6), KID_D, 32); hand(d, s1x, sy-36, 17)
    arm(d, KX+70, 760, lerp(KX+70, s2x, 0.6), lerp(760, sy-40, 0.6), KID_D, 32); hand(d, s2x, sy-36, 17)

    for on, dur in ((T_SLOW, 1.8), (T_NORM, 1.3), (T_AGAIN, 1.3)):
        speak_mark(d, DX+130, 520, t, on, on+dur)
    card(im, EN, KO, 210, min(1, max(0, (t-T_SLOW+0.4)/0.5)), min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('fold_the_laundry', scene, TOTAL, clips, out, preview=pv, preview_times=(1.0, 4.0, 8.2, 14.0))
