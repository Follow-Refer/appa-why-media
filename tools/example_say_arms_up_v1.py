"""appa say: "Arms up!"(아침, 옷 갈아입기). 한 장면 안에서만: 첫째가 서 있고 아빠가 옆에 앉아 있다.
천천히 "Arms up" → 팔을 들면 잠옷 윗도리가 위로 벗겨짐 → 보통 속도로 한 번 → 새 티셔츠가 머리로 쏙,
얼굴이 다시 나옴 → 소매에 팔 넣을 때(행동 끝) 한 번 더 → 팔을 내리면 옷 입기 끝. 마지막 3초 이상 멈춤.
아이 목소리는 합성하지 않는다. 팔 길이는 고정(각도만 바뀜).
사용: python3 example_say_arms_up_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (238, 236, 246); FLOOR = (220, 206, 186); BOARD = (208, 192, 172)
DAD_SHIRT = (160, 190, 170); PANTS = (150, 170, 210); KID_PANTS = (196, 208, 232)
PJ = (214, 232, 244); PJ_DOT = (190, 214, 234)       # 잠옷 윗도리(하늘색 물방울)
UNDER = (250, 244, 232)                               # 런닝
TEE = (246, 214, 140); TEE_D = (232, 196, 120)       # 유치원 티셔츠(노랑)

EN, KO = 'Arms up!', '팔 위로! (만세!)'
T_SLOW, T_NORM, T_AGAIN = 2.6, 5.8, 9.0
TOTAL = 15.0
KX, GY = 470, 1000                                    # 첫째 위치, 바닥
LEG, TORSO, HR = 150, 200, 72
HIP = GY-LEG; SH = HIP-TORSO; HY = SH-HR+10
ARM = 150


def lerp(a, b, k): return a+(b-a)*k


def arm_up(t):
    """0=내림, 1=번쩍. 두 번 든다(잠옷 벗기, 소매 넣기)."""
    a = ease((t-2.8)/0.8) * (1-ease((t-5.0)/0.6))
    b = ease((t-9.2)/0.7) * (1-ease((t-10.1)/0.7))
    return max(a, b)


def pj_off(t): return ease((t-3.6)/1.4)               # 잠옷이 위로 벗겨짐 0→1
def tee_on(t): return ease((t-6.4)/1.6)               # 티셔츠가 머리로 내려옴 0→1
def sleeves(t): return t > 9.8                        # 소매까지 입음


def room(d):
    d.rectangle([0, 0, W, 760], fill=WALL)
    d.rectangle([0, 760, W, H], fill=FLOOR)
    for y in (840, 940, 1040): d.line([0, y, W, y], fill=BOARD, width=3)
    # 창문(아침 햇살)
    d.rounded_rectangle([60, 430, 250, 640], radius=18, fill=(214, 232, 244), outline=(255, 255, 255), width=10)
    d.ellipse([170, 455, 226, 511], fill=(246, 214, 140))


def kid_arms(d, t, color_fn):
    k = arm_up(t)
    th = lerp(0.18, math.pi-0.22, k)
    for s in (-1, 1):
        sx, sy = KX+s*64, SH+26
        hx, hy = sx+s*ARM*math.sin(th), sy+ARM*math.cos(th)
        d.line([sx, sy, hx, hy], fill=SKIN, width=40)
        col = color_fn()
        if col:   # 소매(어깨 쪽 절반)
            mx, my = lerp(sx, hx, 0.55), lerp(sy, hy, 0.55)
            d.line([sx, sy, mx, my], fill=col, width=46)
            d.ellipse([sx-23, sy-23, sx+23, sy+23], fill=col)
        d.ellipse([hx-22, hy-22, hx+22, hy+22], fill=SKIN)


def shirt(d, x, y, col, dot=None):
    d.rounded_rectangle([x-78, y, x+78, y+TORSO+18], radius=44, fill=col)
    if dot:
        for i, (dx, dy) in enumerate(((-40, 40), (20, 70), (-10, 130), (44, 150), (-46, 180))):
            d.ellipse([x+dx-9, y+dy-9, x+dx+9, y+dy+9], fill=dot)


def kid(d, t):
    for dx in (-30, 30):
        d.rounded_rectangle([KX+dx-24, HIP-10, KX+dx+24, GY], radius=20, fill=KID_PANTS)
        d.ellipse([KX+dx-30, GY-18, KX+dx+30, GY+8], fill=SKIN)
    d.rounded_rectangle([KX-74, SH, KX+74, HIP+18], radius=46, fill=UNDER)     # 런닝
    po, to = pj_off(t), tee_on(t)

    def sleeve_col():
        if po < 0.05: return PJ
        if sleeves(t): return TEE
        return None
    kid_arms(d, t, sleeve_col)
    mood = 'wow' if 7.9 < t < 9.0 else 'smile'
    face(d, KX, HY, HR, 0, mood)
    # 잠옷: 팔을 든 채 위로 쭉 → 머리를 지나 아빠 옆 바닥으로
    if po < 1 or t < 5.6:
        if po < 1:
            up = ease(po/0.7); side = ease((po-0.7)/0.3)
            shirt(d, lerp(KX, 960, side), lerp(SH-300*up, 820, side), PJ, PJ_DOT)
    # 티셔츠: 아빠 손 → 머리 위 → 내려와서 얼굴이 쏙
    if t >= 6.0:
        m = ease((t-6.0)/0.4)
        x = lerp(730, KX, m); y = lerp(lerp(700, SH-300, m), SH, to)
        shirt(d, x, y, TEE)
        d.ellipse([x-34, y-14, x+34, y+22], fill=TEE_D)                          # 목 구멍
        if to > 0.98:   # 다 입은 뒤 목 구멍 대신 목선
            d.rounded_rectangle([KX-78, SH, KX+78, SH+TORSO+18], radius=44, fill=TEE)
            d.arc([KX-34, SH-16, KX+34, SH+22], 20, 160, fill=TEE_D, width=6)
            if not sleeves(t):
                pass
            face(d, KX, HY, HR, 0, mood)


def dad(d, t):
    cx = 800
    d.rounded_rectangle([cx-140, 900, cx+60, 954], radius=26, fill=PANTS)    # 앉은 다리
    d.ellipse([cx-166, 896, cx-120, 958], fill=SKIN)
    d.rounded_rectangle([cx-92, 660, cx+92, 940], radius=64, fill=DAD_SHIRT)
    # 손은 가슴 앞(짧은 팔). 처음엔 티셔츠를 들고 있다.
    for s in (-1, 1):
        hx, hy = cx-36+s*34, 790
        d.line([cx+s*60, 710, hx, hy], fill=DAD_SHIRT, width=40)
    if t < 6.0:
        d.rounded_rectangle([cx-110, 760, cx+30, 840], radius=20, fill=TEE)
    for s in (-1, 1):
        hx, hy = cx-36+s*34, 790
        d.ellipse([hx-22, hy-20, hx+22, hy+20], fill=SKIN)
    face(d, cx, 572, 86, 0, mood='smile')
    for on, dur in ((T_SLOW, 1.2), (T_NORM, 0.8), (T_AGAIN, 0.8)):
        speak_mark(d, cx+120, 572, t, on, on+dur)
    # 벗은 잠옷은 아빠 옆 바닥에 개어 둠
    if t > 5.0:
        a = ease((t-5.0)/0.5)
        d.rounded_rectangle([cx+110, 990-60*a, cx+240, 990], radius=18, fill=PJ)
        if a > 0.5:
            d.ellipse([cx+150, 950, cx+166, 966], fill=PJ_DOT); d.ellipse([cx+196, 966, cx+212, 982], fill=PJ_DOT)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    room(d)
    d.text((W/2, 70), '아침, 옷 갈아입기', font=FTI, fill=TXT, anchor='mm')
    dad(d, t); kid(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 220, a, min(1, max(0, (t-4.0)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    if '--frames' in sys.argv:
        for tt in (1.0, 3.4, 4.2, 4.8, 5.4, 6.8, 7.4, 8.4, 9.7, 11.5): scene(tt).resize((540, 540)).save(f'{out}_{tt}.png')
        sys.exit()
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('arms_up', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 4.2, 7.4, 10.0))
