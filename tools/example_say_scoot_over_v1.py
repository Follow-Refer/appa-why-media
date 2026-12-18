"""appa say: "Scoot over."(거실 소파). 한 장면 안에서만: 첫째가 소파 한가운데 앉아 있고, 둘째를 안은 아빠가 옆에 서서 말한다.
천천히 → 보통 속도로 말하면 첫째가 앉은 채로 옆으로 미끄러져 자리를 내고, 아빠가 그 자리에 앉는다.
앉고 나서 한 번 더 들려주고 "Thank you." 마지막 3초 이상 멈춤. 아이 목소리는 합성하지 않는다.
다리는 허벅지 길이를 고정하고 앉은 정도에 따라 앞으로 접힌 모양으로 그린다(늘어남 없음).
사용: python3 example_say_scoot_over_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face

SKIN = (250, 226, 200); WALL = (240, 238, 246); FLOOR = (226, 214, 198); RUG = (236, 226, 212)
SOFA = (186, 206, 226); SOFA_D = (164, 188, 212); SOFA_L = (204, 220, 236)
DAD_SHIRT = (160, 190, 170); DAD_D = (140, 172, 152); PANTS = (150, 170, 210); PANTS_D = (134, 154, 196)
KID_SHIRT = (246, 200, 150); KID_PANTS = (206, 196, 226); KID_PD = (188, 178, 212)
BLANKET = (250, 232, 200); SOCK = (250, 246, 240)

EN, KO = 'Scoot over.', '옆으로 좀 가 줘'
T_SLOW, T_NORM, T_AGAIN, T_THX = 2.3, 4.8, 10.0, 11.7
SLIDE = (5.9, 7.7); SIT = (8.0, 9.5)
TOTAL = 16.0
SEAT = 800; GY = 960
KX0, KX1 = 560, 770
DX0, DX1 = 150, 420


def lerp(a, b, k): return a+(b-a)*k


def sofa(d):
    d.rounded_rectangle([250, 560, 950, 860], radius=60, fill=SOFA)
    d.line([600, 590, 600, 790], fill=SOFA_D, width=5)
    d.rounded_rectangle([290, SEAT-20, 910, 900], radius=26, fill=SOFA_L)
    d.line([600, SEAT-6, 600, 890], fill=SOFA_D, width=5)
    for x in (300, 880): d.rectangle([x, 890, x+22, 930], fill=(190, 160, 134))
    for x in (226, 894): d.rounded_rectangle([x, 690, x+80, 905], radius=36, fill=SOFA_D)


def kid(d, t):
    k = ease((t-SLIDE[0])/(SLIDE[1]-SLIDE[0])); x = lerp(KX0, KX1, k)
    mv = SLIDE[0] < t < SLIDE[1]
    bob = -7*abs(math.sin((t-SLIDE[0])*math.pi/0.6)) if mv else 0
    y = SEAT+bob
    d.rounded_rectangle([x-62, y-150, x+62, y+24], radius=44, fill=KID_SHIRT)
    for s in (-1, 1):                                         # 무릎에서 접힌 다리(앞모습)
        sw = 6*math.sin(t*5+s) if t < 2.2 else 0              # 앞부분: 발 까딱까딱
        d.rounded_rectangle([x+s*32-25, y-6, x+s*32+25+sw*0.3, y+104], radius=22, fill=KID_PD)
        d.ellipse([x+s*32-27, y-12, x+s*32+27, y+36], fill=KID_PANTS)
        d.ellipse([x+s*32-27+sw, y+86, x+s*32+27+sw, y+124], fill=SOCK)
    for s in (-1, 1):                                         # 손은 양옆 방석을 짚음
        d.line([x+s*56, y-120, x+s*76, y-34], fill=KID_SHIRT, width=32)
        d.ellipse([x+s*56-16, y-136, x+s*56+16, y-104], fill=KID_SHIRT)
        d.ellipse([x+s*78-17, y-44, x+s*78+17, y-10], fill=SKIN)
    face(d, x, y-212, 72, 0, 'wow' if 2.6 < t < 4.6 else 'smile')


def dad(d, t):
    k = ease((t-SIT[0])/(SIT[1]-SIT[0]))
    w = ease((t-SIT[0])/0.9)                                  # 먼저 자리 앞으로 옮기고
    s = ease((t-SIT[0]-0.6)/(SIT[1]-SIT[0]-0.6))              # 그다음 앉는다
    x = lerp(DX0, DX1, w); gy = GY+20
    hip = lerp(gy-200, SEAT, s)
    foot = lerp(gy, SEAT+150, s)
    d.rounded_rectangle([x-88, hip-230, x+88, hip+26], radius=62, fill=DAD_SHIRT)
    for q in (-1, 1):
        d.rounded_rectangle([x+q*42-32, hip-8, x+q*42+32, foot], radius=26, fill=PANTS if s < 0.05 else PANTS_D)
        if s >= 0.05: d.ellipse([x+q*42-35, hip-16, x+q*42+35, hip+18+26*s], fill=PANTS)
        d.ellipse([x+q*42-36, foot-22, x+q*42+36, foot+12], fill=SOCK)
    # 포대기로 감싼 둘째를 가슴 앞에 안음
    by = hip-104
    for q in (-1, 1):
        d.line([x+q*80, hip-186, x+q*94, hip-96], fill=DAD_D, width=42)
        d.ellipse([x+q*80-21, hip-207, x+q*80+21, hip-165], fill=DAD_D)
        d.ellipse([x+q*94-21, hip-117, x+q*94+21, hip-75], fill=DAD_D)
    d.rounded_rectangle([x-70, by-40, x+74, by+46], radius=42, fill=BLANKET)
    face(d, x-44, by-18, 42, 0, 'smile', baby=True)
    d.line([x+94, hip-96, x+14, hip-62], fill=DAD_D, width=40); d.ellipse([x-8, hip-82, x+32, hip-42], fill=SKIN)
    d.line([x-94, hip-96, x-64, hip-62], fill=DAD_D, width=40); d.ellipse([x-82, hip-80, x-44, hip-42], fill=SKIN)
    face(d, x, hip-298, 86, 0, 'smile')
    for on, dur in ((T_SLOW, 1.3), (T_NORM, 0.9), (T_AGAIN, 0.9), (T_THX, 0.8)):
        speak_mark(d, x+110, hip-300, t, on, on+dur)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    d.rectangle([0, 880, W, H], fill=FLOOR)
    d.ellipse([150, 910, 1010, 1050], fill=RUG)
    d.text((W/2, 64), '거실, 소파에 같이 앉기', font=FTI, fill=TXT, anchor='mm')
    sofa(d)
    kid(d, t); dad(d, t)
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 200, a, min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_THX, tts('Thank you.', DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('scoot_over', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 4.0, 8.8, 14.5))
