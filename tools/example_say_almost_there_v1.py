"""appa say: "Almost there."(차 안, 할머니 댁 가는 길). 한 장면 안에서만:
옆에서 본 차가 길을 달린다(차는 가운데, 나무·길이 뒤로 지나감). 앞 창에 운전하는 아빠, 가운데 창에 첫째,
뒤 창에 아기 카시트 옆 엄마. 첫째 말풍선 "아직 멀었어?"(글자만, 아이 목소리는 합성하지 않음) →
아빠가 말한다(천천히 한 번, 보통 속도로 한 번). 오른쪽에서 할머니 집이 다가오고 차가 느려질 때 한 번 더.
엄마가 "Look, there's Grandma's house!" 차가 집 앞에 서고 마지막 3초 이상 멈춤.
사용: python3 example_say_almost_there_v1.py out.mp4 [preview.png]"""
import sys, math
sys.path.insert(0, '/home/claude/appa-why-media/tools')
from say import *
from example_yawn_catch_v5 import face
import say
say.FEN = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 96, index=1)
FB = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 40, index=1)

SKY0 = (196, 208, 232); SKY1 = (236, 230, 242)
GRASS = (200, 222, 196); ROAD = (206, 200, 216); LINE = (246, 242, 248)
TREE = (160, 200, 170); TREE_D = (140, 184, 152); TRUNK = (196, 168, 146)
CAR = (150, 176, 216); CAR_D = (128, 154, 198); GLASS = (226, 238, 248); TIRE = (104, 100, 120); HUB = (214, 210, 222)
DAD_SHIRT = (160, 200, 170); KID_SHIRT = (246, 214, 140); MOM_SHIRT = (236, 196, 210); SEAT = (240, 200, 176)
HOUSE = (246, 230, 206); ROOF = (232, 150, 120); DOOR = (196, 160, 136); WIN = (214, 232, 244)

EN, KO = 'Almost there.', '거의 다 왔어'
T_KID = 0.7
T_SLOW, T_NORM, T_AGAIN = 2.3, 5.0, 9.4
T_MOM = 11.3
SLOW0, STOP = 8.4, 12.6           # 차가 느려지기 시작 → 집 앞에 섬
TOTAL = 16.6
FREEZE = TOTAL-3.4
V = 260                           # 배경이 지나가는 속도(px/s)
HOUSE_X = 978                    # 멈췄을 때 집 가운데 x


def speed(t):
    if t < SLOW0: return 1.0
    if t < STOP: return 0.5+0.5*math.cos(math.pi*(t-SLOW0)/(STOP-SLOW0))
    return 0.0


_dist = [0.0]
for i in range(1, int(TOTAL*F)+2):
    _dist.append(_dist[-1]+V*speed((i-0.5)/F)/F)
DTOT = _dist[int(STOP*F)+1]


def dist(t): return _dist[min(len(_dist)-1, int(round(t*F)))]


def bubble(im, x, y, text, col, a):
    if a <= 0: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    w = ld.textlength(text, font=FB)
    ld.polygon([(x-14, y+26), (x+14, y+26), (x, y+50)], fill=(255, 255, 255, int(235*a)))
    ld.rounded_rectangle([x-w/2-28, y-30, x+w/2+28, y+30], radius=30, fill=(255, 255, 255, int(235*a)), outline=col+(int(255*a),), width=5)
    ld.text((x, y), text, font=FB, fill=TXT+(int(255*a),), anchor='mm')
    im.paste(Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB'))


def tree(d, x, base=640):
    d.rectangle([x-10, base-70, x+10, base], fill=TRUNK)
    d.ellipse([x-56, base-190, x+56, base-62], fill=TREE)
    d.ellipse([x-30, base-176, x+10, base-140], fill=TREE_D)


def scene(t):
    tt = min(t, FREEZE)
    im = Image.new('RGB', (W, H), SKY1); d = ImageDraw.Draw(im)
    for y in range(0, 660, 4):
        k = y/660; c = tuple(int(SKY0[i]+(SKY1[i]-SKY0[i])*k) for i in range(3))
        d.rectangle([0, y, W, y+4], fill=c)
    d.rectangle([0, 640, W, H], fill=GRASS)
    d.text((W/2, 64), '차 안, 할머니 댁 가는 길', font=FTI, fill=TXT, anchor='mm')

    s = dist(tt)
    # 할머니 집: 멈췄을 때 HOUSE_X에 오도록 오른쪽에서 다가옴
    hx = HOUSE_X + (DTOT - s)
    # 나무(뒤로 지나감, 집 자리는 비움)
    for i in range(0, 5):
        x = (i*300 - s) % 1500 - 200
        if abs(x-hx) > 200: tree(d, x)
    if hx < W+200:
        d.rectangle([hx-88, 480, hx+88, 650], fill=HOUSE)
        d.polygon([(hx-108, 490), (hx, 390), (hx+108, 490)], fill=ROOF)
        d.rounded_rectangle([hx-30, 560, hx+30, 650], radius=10, fill=DOOR)
        d.rounded_rectangle([hx-74, 516, hx-38, 552], radius=6, fill=WIN)
        d.rounded_rectangle([hx+38, 516, hx+74, 552], radius=6, fill=WIN)
    # 길
    d.rectangle([0, 820, W, 940], fill=ROAD)
    for i in range(-1, 10):
        x = (i*180 - s*1.0) % 1260 - 180
        d.rounded_rectangle([x, 874, x+90, 886], radius=6, fill=LINE)

    # 차(가운데, 오른쪽으로 달림)
    bob = 0 if tt >= STOP else 3*math.sin(tt*9)
    y0 = bob
    d.rounded_rectangle([250, 470+y0, 790, 640+y0], radius=70, fill=CAR)          # 지붕·창 부분
    d.rounded_rectangle([170, 600+y0, 900, 800+y0], radius=56, fill=CAR)          # 몸통
    d.rounded_rectangle([860, 650+y0, 900, 690+y0], radius=12, fill=(250, 232, 170))  # 앞 등
    wins = {'mom': (300, 500, 460, 610), 'kid': (480, 500, 640, 610), 'dad': (660, 500, 770, 610)}
    for k, (a, b, c, e) in wins.items():
        d.rounded_rectangle([a, b+y0, c, e+y0], radius=26, fill=GLASS)
    # 창 속 사람(얼굴은 창 안쪽, 어깨는 창 아래 가장자리에서 잘림)
    happy = tt > T_AGAIN+0.6
    # 엄마 + 아기 카시트(뒤 창)
    d.rounded_rectangle([306, 578+y0, 352, 610+y0], radius=14, fill=SEAT)      # 카시트 손잡이 윗부분
    d.rounded_rectangle([370, 586+y0, 450, 610+y0], radius=16, fill=MOM_SHIRT)
    face(d, 410, 552+y0, 34, 0, 'smile', hair=(110, 84, 74))
    # 첫째(가운데 창)
    d.rounded_rectangle([522, 588+y0, 598, 610+y0], radius=14, fill=KID_SHIRT)
    face(d, 560, 556+y0, 32, 0, 'wow' if happy else 'smile')
    # 아빠(앞 창, 운전) + 핸들
    d.rounded_rectangle([682, 584+y0, 748, 610+y0], radius=14, fill=DAD_SHIRT)
    face(d, 712, 548+y0, 34, 0, 'smile')
    d.line([744, 600+y0, 766, 574+y0], fill=TIRE, width=8)
    for k, (a, b, c, e) in wins.items():
        d.rounded_rectangle([a, b+y0, c, e+y0], radius=26, outline=CAR_D, width=8)
    d.line([250, 612+y0, 790, 612+y0], fill=CAR_D, width=6)
    # 바퀴(굴러감)
    ang = s/48
    for wx in (330, 740):
        d.ellipse([wx-56, 744, wx+56, 856], fill=TIRE); d.ellipse([wx-26, 774, wx+26, 826], fill=HUB)
        for j in range(3):
            a = ang+j*2*math.pi/3
            d.line([wx, 800, wx+22*math.cos(a), 800+22*math.sin(a)], fill=TIRE, width=6)

    # 말풍선·소리 물결
    if T_KID <= t < T_SLOW+1.6:
        a = min(1, (t-T_KID)/0.4, max(0, (T_SLOW+1.6-t)/0.4))
        bubble(im, 560, 440, '아직 멀었어?', KID_SHIRT, a); d = ImageDraw.Draw(im)
    for on, dur in ((T_SLOW, 1.6), (T_NORM, 1.1), (T_AGAIN, 1.1)):
        speak_mark(d, 712, 488+y0, t, on, on+dur)
    speak_mark(d, 410, 492+y0, t, T_MOM, T_MOM+1.8)
    if t >= T_MOM:
        bubble(im, 380, 430, "Look, there's Grandma's house!", MOM_SHIRT, min(1, (t-T_MOM)/0.4)); d = ImageDraw.Draw(im)
    card(im, EN, KO, 200, min(1, max(0, (t-T_SLOW+0.4)/0.5)), min(1, max(0, (t-3.4)/0.6)))
    return im


if __name__ == '__main__':
    out = sys.argv[1]; pv = sys.argv[2] if len(sys.argv) > 2 else None
    setup()
    clips = [(T_SLOW, tts(EN, DAD, 0.8)), (T_NORM, tts(EN, DAD, 1.0)), (T_AGAIN, tts(EN, DAD, 1.0)),
             (T_MOM, tts("Look, there's Grandma's house!", MOM, 1.0))]
    for t0, c in clips: print('clip', t0, round(len(c)/SR, 2))
    build('almost_there', scene, TOTAL, clips, out, preview=pv, preview_times=(1.2, 6.0, 10.2, 15.5))
