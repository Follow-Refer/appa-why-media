"""appa say: "Your turn."(저녁 거실 바닥, 공 굴리기). 한 장면 안에서만: 아빠가 공을 잡고 천천히 → 보통 속도로 말하고
공을 첫째에게 굴려 보낸다. 공이 첫째 앞에 닿으면(행동이 끝날 때) 한 번 더. 둘째는 뒤쪽 매트에 누워 구경.
아이 목소리는 합성하지 않는다. 마지막 3초 멈춤.
사용: python3 example_say_your_turn_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (238, 234, 244); FLOOR = (220, 206, 186); BOARD = (208, 192, 172)
DAD_SHIRT = (160, 190, 170); PANTS = (150, 170, 210); KID_SHIRT = (246, 214, 140); KID_PANTS = (196, 208, 232)
MAT = (214, 232, 244); MAT_D = (190, 214, 234); ONESIE = (240, 196, 200)
BALL = (232, 150, 120); BALL_S = (255, 244, 230)
WIN = (214, 228, 244); WIN_F = (250, 248, 252)

EN, KO = 'Your turn.', '네 차례야'
T_SLOW, T_NORM, T_AGAIN = 2.4, 4.8, 8.7
R0, R1 = 5.4, 8.4            # 공이 굴러가는 시간
TOTAL = 15.0
DX, KX = 290, 830            # 아빠·첫째 몸 가운데
BY = 898                     # 공 중심 높이(바닥 위)
BX0, BX1 = 488, 688          # 공 출발(아빠 발 앞) → 도착(첫째 발 앞)


def room(d):
    d.rectangle([0, 0, W, 700], fill=WALL)
    d.rounded_rectangle([480, 380, 720, 560], radius=14, fill=WIN_F)          # 저녁 창(카드·얼굴과 안 겹치는 자리)
    d.rounded_rectangle([494, 394, 706, 546], radius=10, fill=(176, 186, 222))
    d.ellipse([640, 410, 680, 450], fill=(246, 226, 170))                    # 달
    d.rectangle([0, 700, W, H], fill=FLOOR)
    for y in (790, 900, 1010): d.line([0, y, W, y], fill=BOARD, width=3)


def ball_x(t):
    return BX0+(BX1-BX0)*ease((t-R0)/(R1-R0))


def ball(d, t):
    x = ball_x(t); r = 40
    d.ellipse([x-r, BY+r-6, x+r, BY+r+8], fill=BOARD)                         # 그림자
    d.ellipse([x-r, BY-r, x+r, BY+r], fill=BALL)
    ang = (x-BX0)/r                                                            # 굴러간 만큼 줄무늬 회전
    for k in (0, math.pi):
        a = ang+k
        d.line([x+r*0.9*math.cos(a), BY+r*0.9*math.sin(a), x-r*0.9*math.cos(a+0.9), BY-r*0.9*math.sin(a+0.9)], fill=BALL_S, width=7)


def dad(d, t):
    cx = DX
    d.rounded_rectangle([cx+40, 790, cx+180, 846], radius=26, fill=PANTS)     # 앞으로 뻗은 다리(짧게)
    d.ellipse([cx+160, 784, cx+204, 852], fill=SKIN)                          # 발
    d.rounded_rectangle([cx-90, 590, cx+90, 850], radius=64, fill=DAD_SHIRT)
    # 오른팔: 공을 굴리기 전엔 공 위, 굴린 뒤엔 무릎 위로
    k = ease((t-R0)/0.8)
    hx = (BX0-18)*(1-k)+(cx+110)*k; hy = (BY-44)*(1-k)+(778)*k
    d.line([cx+70, 640, hx, hy], fill=DAD_SHIRT, width=42)
    d.ellipse([cx+48, 618, cx+92, 662], fill=DAD_SHIRT)
    d.ellipse([hx-22, hy-20, hx+22, hy+20], fill=SKIN)
    face(d, cx, 504, 86, 0, mood='smile')
    for on, dur in ((T_SLOW, 1.4), (T_NORM, 0.9), (T_AGAIN, 0.9)):
        speak_mark(d, cx+108, 500, t, on, on+dur)                             # 입 옆 소리 물결


def baby(d, t):
    d.rounded_rectangle([430, 700, 650, 780], radius=24, fill=MAT, outline=MAT_D, width=4)
    kick = 6*math.sin(t*3.2)
    d.rounded_rectangle([500, 716, 610, 762], radius=22, fill=ONESIE)
    d.ellipse([604+kick, 724, 634+kick, 748], fill=SKIN)                       # 발 살짝 꼼지락
    face(d, 474, 738, 32, 0, mood='smile', baby=True)


def kid(d, t):
    cx = KX
    d.rounded_rectangle([cx-170, 796, cx-30, 846], radius=24, fill=KID_PANTS)  # 앞으로 뻗은 다리(왼쪽으로)
    d.ellipse([cx-196, 792, cx-156, 850], fill=SKIN)
    d.rounded_rectangle([cx-74, 640, cx+74, 850], radius=50, fill=KID_SHIRT)
    # 팔: 무릎 위 → 공이 오면 공 쪽으로(짧게)
    k = ease((t-R1+0.5)/0.8)
    for sx, rx0, ry0, rx1, ry1 in ((cx-56, cx-90, 790, BX1+26, BY-34), (cx+40, cx-40, 800, BX1+34, BY+4)):
        hx = rx0*(1-k)+rx1*k; hy = ry0*(1-k)+ry1*k
        d.line([sx, 690, hx, hy], fill=KID_SHIRT, width=28)
        d.ellipse([hx-16, hy-15, hx+16, hy+15], fill=SKIN)
    face(d, cx, 576, 70, 0, mood='wow' if R1-0.4 < t < R1+2.4 else 'smile')


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    room(d)
    d.text((W/2, 70), '저녁 거실, 공 굴리기', font=FTI, fill=TXT, anchor='mm')
    baby(d, t); dad(d, t); kid(d, t); ball(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 200, a, min(1, max(0, (t-3.9)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('your_turn', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 6.6, 9.2, None))
