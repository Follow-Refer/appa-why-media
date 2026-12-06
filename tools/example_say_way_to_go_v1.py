"""appa say: "Way to go!"(거실 매트, 엎드려 놀기). 한 장면 안에서만: 둘째가 매트에 엎드려 있고,
첫째가 조금 떨어진 앞에서 딸랑이를 흔든다. 둘째가 천천히 고개를 들어 팔꿈치로 버티면
아빠가 천천히 한 번 → 보통 속도로 한 번 → 고개를 다 들었을 때(행동 끝) 박수 치며 한 번 더.
아이 목소리는 합성하지 않는다. 마지막 3초 이상 멈춤.
사용: python3 example_say_way_to_go_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (238, 236, 246); FLOOR = (220, 206, 186); BOARD = (208, 192, 172)
MAT = (214, 232, 244); MAT_D = (190, 214, 234)
DAD_SHIRT = (160, 190, 170); PANTS = (150, 170, 210); KID_SHIRT = (246, 214, 140); KID_PANTS = (196, 208, 232)
ONESIE = (240, 196, 200); ONESIE_D = (226, 176, 184)
RATTLE = (232, 150, 120); RATTLE_H = (246, 214, 140)

EN, KO = 'Way to go!', '잘했어!'
T_SLOW, T_NORM, T_AGAIN = 2.6, 5.6, 9.0
L0, L1 = 1.8, 8.6            # 둘째가 고개를 드는 시간
TOTAL = 15.0
MY = 760                     # 매트 윗면


def lift(t): return ease((t-L0)/(L1-L0))


def room(d):
    d.rectangle([0, 0, W, 700], fill=WALL)
    d.rectangle([0, 700, W, H], fill=FLOOR)
    for y in (800, 920, 1040): d.line([0, y, W, y], fill=BOARD, width=3)
    d.rounded_rectangle([300, MY, 760, MY+70], radius=26, fill=MAT, outline=MAT_D, width=5)


def baby(d, t):
    k = lift(t)
    # 몸통(엎드림, 옆에서 본 모습): 왼쪽이 머리 쪽
    d.rounded_rectangle([470, MY-62, 690, MY+4], radius=32, fill=ONESIE)
    d.ellipse([672, MY-40, 712, MY], fill=SKIN)                           # 발
    # 팔꿈치로 버티는 팔(짧게): 고개를 들수록 가슴 아래로 세워짐
    ay = MY-14-14*k
    d.rounded_rectangle([452, ay, 500, MY+2], radius=16, fill=ONESIE_D)
    d.ellipse([440, MY-18, 476, MY+4], fill=SKIN)                          # 손
    # 머리: 처음엔 매트 가까이, 들면 위로
    hx = 438; hy = MY-36-74*k
    d.rounded_rectangle([hx, hy+10, 520, MY-20], radius=24, fill=ONESIE)       # 목·어깨(머리와 몸 잇기)
    face(d, hx, hy, 50, 0, mood='wow' if k > 0.85 else 'smile', baby=True)


def kid(d, t):
    cx = 190
    d.rounded_rectangle([cx-70, 830, cx+90, 884], radius=26, fill=KID_PANTS)   # 무릎 꿇고 앉은 다리
    d.rounded_rectangle([cx-66, 640, cx+66, 860], radius=48, fill=KID_SHIRT)
    # 딸랑이: 아기 얼굴에서 조금 떨어진 앞쪽, 살랑살랑
    sh = 7*math.sin(t*9) if t < L1+0.3 else 0
    rx, ry = 328+sh, 640
    d.line([cx+40, 700, rx-16, ry+44], fill=KID_SHIRT, width=28)             # 짧은 팔
    d.ellipse([rx-30, ry+30, rx-2, ry+58], fill=SKIN)                        # 손
    d.line([rx-14, ry+40, rx, ry+6], fill=RATTLE_H, width=10)                # 손잡이
    d.ellipse([rx-22, ry-34, rx+22, ry+10], fill=RATTLE)
    d.ellipse([rx-8, ry-22, rx+6, ry-8], fill=(250, 236, 222))
    face(d, cx, 570, 68, 0, mood='wow' if lift(t) > 0.85 else 'smile')


def dad(d, t):
    cx = 880
    d.rounded_rectangle([cx-120, 836, cx+60, 890], radius=26, fill=PANTS)    # 앉은 다리(앞으로 짧게)
    d.ellipse([cx-146, 832, cx-104, 894], fill=SKIN)
    d.rounded_rectangle([cx-90, 600, cx+90, 880], radius=64, fill=DAD_SHIRT)
    # 손: 무릎 위 → 마지막 말에서 가슴 앞 박수
    c = ease((t-T_AGAIN+0.4)/0.4)
    clap = 10*abs(math.sin((t-T_AGAIN)*10)) if T_AGAIN < t < T_AGAIN+1.4 else 0
    for s in (-1, 1):
        hx0, hy0 = cx-30+s*34, 820
        hx1, hy1 = cx-40+s*(14+clap), 700
        hx = hx0*(1-c)+hx1*c; hy = hy0*(1-c)+hy1*c
        d.line([cx+s*58, 650, hx, hy], fill=DAD_SHIRT, width=40)
        d.ellipse([hx-22, hy-20, hx+22, hy+20], fill=SKIN)
    face(d, cx, 512, 86, 0, mood='smile')
    for on, dur in ((T_SLOW, 1.4), (T_NORM, 0.9), (T_AGAIN, 0.9)):
        speak_mark(d, cx-136, 512, t, on, on+dur)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    room(d)
    d.text((W/2, 70), '거실 매트, 엎드려 놀기', font=FTI, fill=TXT, anchor='mm')
    kid(d, t); baby(d, t); dad(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 220, a, min(1, max(0, (t-4.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('way_to_go', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 4.0, 9.4, None))
