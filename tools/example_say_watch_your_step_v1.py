"""appa say: "Watch your step."(공원 계단, 놀이터 가는 길). 한 장면 안에서만:
서리 앉은 계단 위. 첫째가 신나서 들썩이다 멈추고, 아기띠를 한 아빠가 한 손은 난간, 한 손은 첫째 손.
아빠가 말한다(천천히 한 번, 보통 속도로 한 번). 둘이 한 칸씩 내려가 맨 아래에 닿으면 아빠가 한 번 더.
아이 목소리는 합성하지 않는다. 마지막 3초 이상 멈춤. 팔은 몸 크기에 맞게 짧게.
사용: python3 example_say_watch_your_step_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); SKY0 = (214, 226, 242); SKY1 = (240, 238, 246)
GRASS = (196, 222, 196); STONE = (214, 210, 222); STONE_D = (190, 186, 204); FROST = (255, 255, 255)
RAIL = (150, 160, 200); SUNNY = (246, 214, 140); TREE = (160, 200, 170); TRUNK = (196, 170, 140)
SLIDE = (232, 150, 120); DAD_SHIRT = (160, 200, 170); KID_SHIRT = (246, 214, 140)
PANTS = (150, 170, 210); HAIR = (120, 96, 82); CARRIER = (196, 208, 232); BABY_HAT = (232, 190, 200)

EN, KO = 'Watch your step.', '발밑 조심해.'
T_SLOW, T_NORM = 2.2, 4.7
S0, S1 = 6.6, 10.6          # 내려가기 시작, 맨 아래 도착
T_AGAIN = 10.9
TOTAL = 15.4
LAND, GROUND = 780, 940     # 계단 위 높이, 땅 높이
EDGES = [440, 540, 640, 740]  # 각 칸 앞 모서리
STEP_H = 40


def lerp(a, b, k): return a+(b-a)*k


def floor_y(x):
    """계단 높이(모서리 근처는 부드럽게)."""
    y = LAND
    for e in EDGES:
        y += STEP_H*ease((x-e+10)/40)
    return y


def bg(d):
    for y in range(0, H):
        k = y/H; d.line([0, y, W, y], fill=tuple(int(lerp(a, b, k)) for a, b in zip(SKY0, SKY1)))
    d.ellipse([620, 420, 700, 500], fill=SUNNY)
    # 멀리 놀이터 미끄럼틀과 나무
    d.rectangle([0, 700, W, H], fill=GRASS)
    d.rounded_rectangle([930, 560, 970, 700], radius=16, fill=TRUNK)
    d.ellipse([870, 450, 1040, 610], fill=TREE)
    d.polygon([(800, 700), (850, 560), (870, 560), (830, 700)], fill=SLIDE)
    d.line([850, 560, 850, 700], fill=STONE_D, width=10)


def stairs(d):
    d.rectangle([0, LAND, EDGES[0], H], fill=STONE)
    d.rectangle([0, LAND, EDGES[0], LAND+10], fill=FROST)
    for i, e in enumerate(EDGES):
        top = LAND+STEP_H*(i+1); right = EDGES[i+1] if i+1 < len(EDGES) else W
        d.rectangle([e, top, right, H], fill=STONE if i < 3 else GRASS)
        d.line([e, top-STEP_H, e, top], fill=STONE_D, width=6)
        if i < 3:
            d.rectangle([e, top, right, top+8], fill=FROST)
            for fx in range(e+14, right-10, 34): d.ellipse([fx, top+1, fx+12, top+7], fill=(236, 240, 250))
    # 난간(사람 뒤)
    d.line([60, LAND-150, EDGES[0], LAND-150], fill=RAIL, width=14)
    d.line([EDGES[0], LAND-150, EDGES[-1]+20, GROUND-150], fill=RAIL, width=14)
    for x in (80, 400, EDGES[-1]+20):
        d.line([x, floor_y(x)-150, x, floor_y(x)], fill=RAIL, width=10)


def person(d, x, gy, leg, torso, w, hr, shirt, mood, step_k=0, baby=False):
    """옆에서 본 사람(앞 보는 얼굴). 어깨·손 위치 반환."""
    hip = gy-leg; sh = hip-torso; hy = sh-hr+8
    sw = 18*math.sin(step_k*math.pi)
    for dx in (-w*0.4, w*0.4):
        d.rounded_rectangle([x+dx-w*0.28+sw*(1 if dx > 0 else -1), hip-10, x+dx+w*0.28+sw*(1 if dx > 0 else -1), gy], radius=int(w*0.25), fill=PANTS)
    d.rounded_rectangle([x-w, sh, x+w, hip+16], radius=int(w*0.6), fill=shirt)
    face(d, x, hy, hr, 0, mood)
    return sh, hy


def scene(t):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    bg(d); stairs(d)
    d.text((W/2, 64), '공원 계단, 놀이터 가는 길', font=FTI, fill=TXT, anchor='mm')

    p = ease((t-S0)/(S1-S0))                 # 0→1 전체 내려가기
    kx = lerp(350, 900, p); dxp = kx-150     # 아빠는 첫째 왼쪽(뒤)
    # 한 칸씩 걷는 느낌: 작은 위아래 출렁임
    walk = (t-S0)/(S1-S0)*5 if S0 < t < S1 else 0
    bob = 6*abs(math.sin(walk*math.pi))
    # 처음 2초: 첫째가 들썩들썩
    hop = 14*abs(math.sin(t*7)) if t < 1.9 else 0

    # 아빠(뒤)
    dgy = floor_y(dxp)-bob
    dsh, dhy = person(d, dxp, dgy, 150, 160, 74, 62, DAD_SHIRT, 'smile', walk)
    # 아기띠 + 아기(가슴 앞)
    cb = dsh+40
    d.rounded_rectangle([dxp-46, cb, dxp+46, cb+96], radius=34, fill=CARRIER)
    face(d, dxp, cb-6, 30, 0, 'smile', baby=True)
    d.chord([dxp-31, cb-40, dxp+31, cb+4], 180, 360, fill=BABY_HAT)
    # 아빠 왼손: 난간 위
    rail_y = floor_y(dxp-60)-150
    d.line([dxp-60, dsh+30, dxp-84, rail_y+4], fill=DAD_SHIRT, width=30)
    d.ellipse([dxp-104, rail_y-14, dxp-66, rail_y+22], fill=SKIN)
    for on, dur in ((T_SLOW, 1.7), (T_NORM, 1.2), (T_AGAIN, 1.2)):
        speak_mark(d, dxp+30, dhy-86, t, on, on+dur)

    # 첫째(앞)
    kgy = floor_y(kx)-bob-hop
    mood = 'wow' if t < T_SLOW else 'smile'
    ksh, khy = person(d, kx, kgy, 96, 104, 50, 50, KID_SHIRT, mood, walk+0.5)
    # 손잡기: 아빠 오른손과 첫째 왼손이 가운데서 만남
    hx, hy = (dxp+74+kx-50)/2, (dsh+110+ksh+60)/2
    d.line([dxp+64, dsh+36, hx, hy], fill=DAD_SHIRT, width=30)
    d.line([kx-44, ksh+26, hx+6, hy], fill=KID_SHIRT, width=24)
    d.ellipse([hx-20, hy-18, hx+20, hy+20], fill=SKIN)
    # 첫째 오른팔: 몸 옆에 짧게
    d.line([kx+44, ksh+26, kx+58, ksh+86], fill=KID_SHIRT, width=24)
    d.ellipse([kx+44, ksh+76, kx+74, ksh+106], fill=SKIN)

    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 190, a, min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('watch_your_step', scene, TOTAL, clips, out, preview=pv, preview_times=(1.0, 3.8, 8.6, 12.5))
