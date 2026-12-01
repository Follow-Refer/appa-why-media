"""appa say: "Night night."(잠자리, 불 끄기 전). 한 장면 안에서만: 첫째는 침대에 누워 이불을 덮고 있고,
오른쪽 아기 침대에 둘째. 왼쪽에 선 아빠가 말하고, 스탠드 쪽으로 손을 뻗어 불을 끄면 방이 어두워지고
창밖 달이 보인다. 불이 꺼진 뒤 아빠가 한 번 더 말하고, 첫째가 눈을 감는다.
소리: 아빠 목소리로 천천히 → 보통 속도 → (불이 꺼지면) 한 번 더. 아이 목소리는 합성하지 않는다. 마지막 3초 멈춤.
사용: python3 example_say_night_night_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face, bassinet_baby

SKIN = (250, 226, 200); WALL = (226, 220, 240); FLOOR = (214, 204, 190); TRIM = (204, 196, 220)
DAD_SHIRT = (160, 200, 170); PANTS = (150, 170, 210); HAIR = (120, 96, 82); INK = (70, 66, 84)
BED = (214, 190, 160); BED_D = (190, 164, 134); PILLOW = (250, 246, 240)
BLANKET = (196, 214, 236); BLANKET_D = (170, 192, 222)
LAMP_SHADE = (246, 214, 140); LAMP_BASE = (200, 186, 216); TABLE = (226, 200, 170)
NIGHT = (70, 76, 130)

EN, KO = 'Night night.', '잘 자.'
T_SLOW, T_NORM, T_AGAIN = 2.2, 5.0, 10.0
R0, R1 = 7.2, 8.6           # 아빠 손이 스탠드로
OFF0, OFF1 = 8.8, 9.6       # 불 꺼짐(방 어두워짐)
BK0, BK1 = 9.0, 10.0        # 손 내려옴
EYE0 = 11.0                 # 첫째 눈 감음
TOTAL = 14.6
DX = 300                    # 아빠
LX = 110                    # 스탠드
GY = 1000
KHX, KHY = 520, 700         # 첫째 얼굴(베개 위)
BXR = 930                   # 아기 침대


def backdrop(d, dark):
    d.rectangle([0, 0, W, 880], fill=WALL)
    d.rectangle([0, 860, W, 880], fill=TRIM)
    d.rectangle([0, 880, W, H], fill=FLOOR)
    # 창문(밤하늘 + 달), 카드 아래쪽 오른편
    d.rounded_rectangle([700, 400, 900, 560], radius=18, fill=(150, 160, 206), outline=TRIM, width=8)
    d.line([800, 400, 800, 560], fill=TRIM, width=6)
    d.ellipse([826, 420, 876, 470], fill=(250, 236, 180)); d.ellipse([842, 414, 890, 462], fill=(150, 160, 206))


def lamp(d, on):
    d.rounded_rectangle([40, 760, 190, 790], radius=10, fill=TABLE)
    d.rounded_rectangle([56, 786, 76, GY], radius=6, fill=TABLE); d.rounded_rectangle([154, 786, 174, GY], radius=6, fill=TABLE)
    d.rounded_rectangle([LX-14, 650, LX+14, 762], radius=8, fill=LAMP_BASE)
    d.polygon([(LX-62, 650), (LX+62, 650), (LX+38, 570), (LX-38, 570)], fill=LAMP_SHADE)


def glow(im, on):
    """스탠드 불빛(켜져 있을 때만, on 0~1)."""
    if on <= 0: return
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    for k, r in enumerate((200, 140, 90)):
        d.ellipse([LX-r, 660-r, LX+r, 660+r], fill=(255, 236, 170, int(on*(26+18*k))))
    im.paste(Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB'))


def bed(d, t):
    d.rounded_rectangle([380, 560, 420, GY], radius=14, fill=BED_D)                   # 머리판
    d.rounded_rectangle([400, 760, 840, 850], radius=20, fill=BED)                     # 침대 틀
    for x in (414, 806): d.rounded_rectangle([x, 840, x+22, GY], radius=8, fill=BED_D)
    d.rounded_rectangle([430, 700, 610, 770], radius=34, fill=PILLOW)                  # 베개
    sleepy = t >= EYE0
    face(d, KHX, KHY-6, 66, 0, mood='smile')
    if sleepy:                                                                         # 감은 눈
        a = min(1, (t-EYE0)/0.4)
        r = 66; ex = r*0.38; ey = KHY-6+r*0.08; er = r*0.10
        for sx in (KHX-ex, KHX+ex):
            d.ellipse([sx-er-3, ey-er*1.1-3, sx+er+3, ey+er*1.1+3], fill=SKIN)
            d.arc([sx-er*1.6, ey-er*1.2, sx+er*1.6, ey+er*1.2], 20, 160, fill=INK, width=5)
    d.rounded_rectangle([560, 726, 830, 800], radius=30, fill=BLANKET)                 # 이불
    d.line([560, 744, 830, 744], fill=BLANKET_D, width=6)


def arm(d, sx, sy, hx, hy, col, w=40):
    d.line([sx, sy, hx, hy], fill=col, width=w)
    d.ellipse([sx-w/2, sy-w/2, sx+w/2, sy+w/2], fill=col)
    d.ellipse([hx-21, hy-20, hx+21, hy+20], fill=SKIN)


def dad(d, t):
    cx = DX
    for dx in (-36, 36):
        d.rounded_rectangle([cx+dx-28, 740, cx+dx+28, GY], radius=26, fill=PANTS)
        d.ellipse([cx+dx-32, GY-20, cx+dx+32, GY+12], fill=SKIN)
    d.rounded_rectangle([cx-100, 500, cx+100, 760], radius=70, fill=DAD_SHIRT)
    # 왼팔: 스탠드 쪽으로 뻗었다가 내려옴(짧은 팔 길이 안에서)
    e = ease((t-R0)/(R1-R0)) - ease((t-BK0)/(BK1-BK0))
    hx = cx-118-(cx-118-(LX+70))*e; hy = 700-(700-640)*e
    arm(d, cx-90, 530, hx, hy, DAD_SHIRT)
    arm(d, cx+90, 530, cx+118, 700, DAD_SHIRT)
    face(d, cx, 410, 96, 0, mood='smile')
    for on, dur in ((T_SLOW, 1.4), (T_NORM, 1.0), (T_AGAIN, 1.0)):
        speak_mark(d, cx+126, 410, t, on, on+dur)


def scene(t):
    im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im)
    on = 1-ease((t-OFF0)/(OFF1-OFF0))
    backdrop(d, 1-on); glow(im, on); d = ImageDraw.Draw(im)
    lamp(d, on); bed(d, t); bassinet_baby(d, BXR, 960); dad(d, t)
    dk = 1-on                                                                          # 방 어두워짐(그래도 다 보이게)
    if dk > 0:
        layer = Image.new('RGBA', im.size, NIGHT+(int(110*dk),))
        im.paste(Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB'))
        d2 = ImageDraw.Draw(im)                                                        # 달은 밝게 다시
        k = 110*dk/255; win = tuple(int(c*(1-k)+n*k) for c, n in zip((150, 160, 206), NIGHT))
        d2.ellipse([826, 420, 876, 470], fill=(250, 236, 180)); d2.ellipse([842, 414, 890, 462], fill=win)
    d = ImageDraw.Draw(im)
    d.text((W/2, 70), '잠자리, 불 끄기 전', font=FTI, fill=TXT if dk < 0.5 else (240, 236, 250), anchor='mm')
    a = min(1, max(0, (t-T_SLOW+0.4)/0.5))
    card(im, EN, KO, 200, a, min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('night_night', scene, TOTAL, clips, out, preview=pv, preview_times=(0.8, 4.5, 8.4, 13.8))
