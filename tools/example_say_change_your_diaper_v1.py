"""appa say: "Let's change your diaper."(거실, 기저귀 매트 위). 한 장면 안에서만: 둘째가 매트에 누워 있고 아빠가 옆에 앉아 말한다.
첫째가 새 기저귀를 들고 와서 매트 옆에 놓아 주고, 아빠가 새 기저귀로 갈아 준다.
천천히 한 번 → 첫째가 기저귀를 들고 걸어올 때 보통 속도로 → 첫째가 도착해 기저귀를 건넬 때 한 번 더 → 새 기저귀로 바뀜, 반짝.
마지막 3초 이상 멈춤. 아이 목소리는 합성하지 않는다. 팔 길이는 고정(각도만 바뀜).
사용: python3 example_say_change_your_diaper_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face
import say
say.FEN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 72, index=1)   # 긴 문장이라 카드 글자를 조금 작게

SKIN = (250, 226, 200); WALL = (240, 236, 244); FLOOR = (226, 216, 202); RUG = (214, 232, 244)
DAD_SHIRT = (160, 190, 170); PANTS = (150, 170, 210); KID_SHIRT = (246, 200, 150); KID_PANTS = (196, 208, 232)
MAT = (246, 214, 140); MAT_D = (232, 196, 120); ONESIE = (236, 196, 204)
OLD = (226, 222, 210); NEW = (255, 255, 255); TAB = (140, 160, 210)

EN, KO = "Let's change your diaper.", '기저귀 갈자'
T_SLOW, T_NORM, T_AGAIN = 2.2, 5.2, 8.6
TOTAL = 15.5
GY = 960
KLEG, KTORSO, KR, KARM = 120, 150, 58, 100


def lerp(a, b, k): return a+(b-a)*k


def kid_x(t):
    if t < 4.6: return 1230
    if t < 8.2: return lerp(1230, 960, ease((t-4.6)/3.6))
    return 960


def walking(t): return 4.6 < t < 8.2


def diaper(d, x, y, s=1.0, col=NEW):
    """접힌 기저귀(위에서 본 모양). (x, y)는 가운데."""
    d.rounded_rectangle([x-46*s, y-30*s, x+46*s, y+30*s], radius=int(18*s), fill=col, outline=(206, 210, 222), width=3)
    for sx in (-1, 1):
        d.rounded_rectangle([x+sx*46*s-12*s, y-24*s, x+sx*46*s+12*s, y-8*s], radius=int(6*s), fill=TAB)


def room(d):
    d.rectangle([0, 860, W, H], fill=FLOOR)
    d.ellipse([120, 830, 960, 1010], fill=RUG)


def dad(d, t):
    x, y = 220, 610                              # 매트 왼쪽 뒤에 앉음(무릎 꿇음)
    d.rounded_rectangle([x-110, 820, x+110, 900], radius=40, fill=PANTS)   # 접은 다리
    d.rounded_rectangle([x-96, y, x+96, 860], radius=66, fill=DAD_SHIRT)
    # 짧은 팔: 아기 쪽으로 살짝(손은 매트 위)
    d.line([x+70, y+80, x+130, y+180], fill=DAD_SHIRT, width=40)
    d.ellipse([x+110, y+160, x+156, y+206], fill=SKIN)
    face(d, x, y-90, 84, 0, 'smile')
    for on, dur in ((T_SLOW, 2.0), (T_NORM, 1.5), (T_AGAIN, 1.5)):
        speak_mark(d, x+112, y-96, t, on, on+dur)


def baby(d, t):
    # 매트
    d.rounded_rectangle([400, 790, 900, 870], radius=30, fill=MAT)
    d.rounded_rectangle([400, 850, 900, 870], radius=10, fill=MAT_D)
    # 누운 아기: 머리 왼쪽, 몸 가운데, 다리 오른쪽 위로 살짝
    kick = math.sin(t*3.2)*6 if t > 12.2 else 0
    for j, dy in enumerate((-14, 14)):
        ky = kick if j == 0 else -kick
        d.rounded_rectangle([690, 752+dy+ky, 780, 786+dy+ky], radius=17, fill=ONESIE)
        d.ellipse([770, 750+dy+ky, 806, 788+dy+ky], fill=SKIN)
    d.rounded_rectangle([530, 730, 680, 808], radius=38, fill=ONESIE)
    # 기저귀(엉덩이 쪽): 헌 것 → 새 것
    k = ease((t-10.8)/1.4)
    col = tuple(int(lerp(a, b, k)) for a, b in zip(OLD, NEW))
    d.rounded_rectangle([646, 732, 708, 806], radius=24, fill=col, outline=(206, 210, 222), width=3)
    if k > 0.6: d.rounded_rectangle([652, 740, 672, 754], radius=6, fill=TAB)
    face(d, 475, 760, 58, 0, 'wow' if (T_SLOW < t < T_SLOW+2.0 or T_AGAIN < t < T_AGAIN+1.5) else 'smile', baby=True)
    if 12.2 < t < 13.4:                          # 보송보송 반짝
        a = (t-12.2)/1.2; r = 34+24*a
        for q in range(4):
            ang = q*math.pi/2+0.4
            d.line([677+r*0.55*math.cos(ang), 700+r*0.55*math.sin(ang), 677+r*math.cos(ang), 700+r*math.sin(ang)], fill=(232, 150, 120), width=6)


def kid(d, t):
    x = kid_x(t)
    hip = GY-KLEG; sh = hip-KTORSO
    step = math.sin(t*9)*10 if walking(t) else 0
    for i, dx in enumerate((-24, 24)):
        lift = step if i == 0 else -step
        d.rounded_rectangle([x+dx-20, hip-10, x+dx+20, GY-max(0, lift)], radius=18, fill=KID_PANTS)
        d.ellipse([x+dx-26, GY-16-max(0, lift), x+dx+26, GY+8-max(0, lift)], fill=SKIN)
    d.rounded_rectangle([x-62, sh, x+62, hip+14], radius=40, fill=KID_SHIRT)
    # 왼팔(아빠 쪽)에 새 기저귀. 9.4~10.2 팔을 앞으로 내밀어 매트 옆에 내려놓음
    give = ease((t-9.4)/0.8)
    for s in (-1, 1):
        sx, sy = x+s*54, sh+22
        ang = lerp(0.35, 1.25, give) if s == -1 and t < 10.6 else (lerp(1.25, 0.15, ease((t-10.6)/0.5)) if s == -1 else 0.15)
        hx, hy = sx+s*KARM*math.sin(ang), sy+KARM*math.cos(ang)
        d.line([sx, sy, hx, hy], fill=KID_SHIRT, width=30)
        d.ellipse([hx-17, hy-17, hx+17, hy+17], fill=SKIN)
        if s == -1 and t < 10.3: diaper(d, hx, hy+24, 0.7)
    face(d, x, sh-KR+8, KR, 0, 'wow' if 8.2 < t < 9.6 else 'smile')
    # 내려놓은 기저귀는 아기에게로(10.3~10.8 매트 위에 있다가 사라지며 아기 기저귀가 바뀜)
    if 10.3 <= t < 11.2:
        a = 1-ease((t-10.8)/0.4)
        if a > 0.02: diaper(d, 850, 820, 0.7)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    room(d)
    d.text((W/2, 70), '거실, 기저귀 갈 시간', font=FTI, fill=TXT, anchor='mm')
    baby(d, t); dad(d, t); kid(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 220, a, min(1, max(0, (t-3.6)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    if '--frames' in sys.argv:
        for tt in (1.0, 4.6, 7.0, 9.0, 9.9, 10.6, 11.6, 13.0): scene(tt).resize((540, 540)).save(f'{out}_{tt}.png')
        sys.exit()
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('change_diaper', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 5.6, 9.9, 13.0))
