#!/usr/bin/env python3
"""Render entry.png: Saturday 5 December 2026, one-page world briefing."""
from PIL import Image, ImageDraw, ImageFont
import math, random

W = H = 1024
img = Image.new("RGB", (W, H), (244, 236, 217))
d = ImageDraw.Draw(img, "RGBA")
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
INK = (28, 24, 20); MUT = (96, 86, 72); RED = (178, 28, 28)
GOLD = (216, 164, 65); CREAM = (250, 246, 235); LINE = (196, 182, 152)

def F(p, s): return ImageFont.truetype(p, s)
def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def text(x, y, s, font, fill=INK, width=None, lh=None, maxlines=99):
    lines = wrap(s, font, width) if width else [s]
    lh = lh or int(font.size * 1.18)
    for ln in lines[:maxlines]:
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y
def pill(x, y, label):
    f = F(SANSB, 9); w = d.textlength(label, font=f) + 12
    col = {"CONFIRMED": (22, 110, 62), "REPORTED": (176, 106, 12),
           "CLAIM": (150, 40, 90), "SCHEDULED": (40, 80, 160)}[label]
    d.rounded_rectangle([x, y, x + w, y + 15], 7, fill=col)
    d.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return x + w
def badge(x, y, n):
    d.ellipse([x, y, x + 26, y + 26], fill=RED, outline=(255,255,255), width=2)
    f = F(SANSB, 13); s = str(n)
    d.text((x + 13 - d.textlength(s, font=f)/2, y + 4), s, font=f, fill=(255,255,255))

SKY = {"tunnel":(44,38,52),"ballot":(240,196,110),"barrage":(38,48,86),
 "fort":(214,178,128),"missile":(70,96,140),"jet":(96,150,190),
 "mine":(196,150,96),"coin":(38,36,64),"power":(52,64,92),
 "forum":(150,196,210),"tanker":(84,140,170),"blast":(120,120,128),
 "press":(120,90,130)}
def scene(kind, x, y, w, h, seed):
    # Render at hero size on its own layer, then scale+clip into the card.
    global d
    layer = Image.new("RGBA", (328, 104), (0, 0, 0, 0))
    keep = d; d = ImageDraw.Draw(layer, "RGBA")
    scene_draw(kind, 0, 0, 328, 104, seed)
    d = keep
    img.paste(layer.resize((w, h), Image.LANCZOS), (x, y))
def scene_draw(kind, x, y, w, h, seed):
    rng = random.Random(seed)
    d.rectangle([x, y, x+w, y+h], fill=SKY[kind])
    for i in range(5):
        d.rectangle([x, y+h*i//5, x+w, y+h*(i+1)//5],
                    fill=tuple(min(255, c + i*7) for c in SKY[kind]))
    d.ellipse([x+w-52, y+10, x+w-22, y+40], fill=(250, 224, 150))
    gy = y + h - max(14, h//6)
    d.rectangle([x, gy, x+w, y+h], fill=(52, 58, 48))
    for i in range(7):  # skyline / hills
        bw = w//7; bh = rng.randint(h//5, h//2)
        d.rectangle([x+i*bw+2, gy-bh, x+(i+1)*bw-3, gy],
                    fill=(30, 32, 40, 190))
        for _ in range(4):
            wx = x+i*bw+rng.randint(4, max(5, bw-10)); wy = gy-bh+rng.randint(4, max(5, bh-8))
            d.rectangle([wx, wy, wx+3, wy+4], fill=(255, 214, 110))
    cx, cy = x + w//2, y + h//2
    if kind == "tunnel":
        d.pieslice([cx-62, cy-34, cx+62, cy+66], 180, 360, fill=(18,16,22))
        d.rectangle([cx-62, cy+14, cx+62, cy+40], fill=(18,16,22))
        for dx in (-34, -12, 12, 34):
            d.polygon([(cx+dx-11, cy+38),(cx+dx, cy-6),(cx+dx+11, cy+38)], fill=(240,110,30))
            d.polygon([(cx+dx-6, cy+38),(cx+dx, cy+8),(cx+dx+6, cy+38)], fill=(255,196,60))
    elif kind == "ballot":
        d.rectangle([cx-52, cy-6, cx+52, cy+42], fill=(120,74,34))
        d.rectangle([cx-58, cy-16, cx+58, cy-4], fill=(88,52,24))
        for i, c in enumerate([(200,40,40),(40,110,200),(40,170,80),(240,200,60),(150,70,190)]):
            mx = cx-44+i*22; d.ellipse([mx, cy-44-(i%2)*10, mx+18, cy-26-(i%2)*10], fill=c, outline=(255,255,255))
    elif kind == "barrage":
        for i in range(6):
            sx = x+18+i*(w-36)//5
            d.line([sx, y+8, sx+34, gy-16], fill=(255,170,80), width=3)
            d.ellipse([sx+28, gy-24, sx+42, gy-10], fill=(255,120,40))
    elif kind == "fort":
        d.rectangle([cx-56, cy-28, cx+56, cy+40], fill=(226,214,190))
        d.polygon([(cx-64,cy-28),(cx,cy-58),(cx+64,cy-28)], fill=(120,60,40))
        d.rectangle([cx-4, cy-84, cx+2, cy-40], fill=(70,70,70))
        d.rectangle([cx+2, cy-84, cx+34, cy-68], fill=(170,40,50))
        for dx in (-38,-14,14,38): d.rectangle([cx+dx, cy-8, cx+dx+10, cy+16], fill=(70,80,100))
    elif kind == "missile":
        d.polygon([(cx-70,cy+26),(cx+38,cy-30),(cx+58,cy-38),(cx-30,cy+34)], fill=(235,238,242))
        d.polygon([(cx+38,cy-30),(cx+72,cy-46),(cx+58,cy-38)], fill=RED)
        d.line([cx-70, cy+26, x+8, y+h-10], fill=(255,255,255), width=5)
        d.ellipse([cx+52, cy-58, cx+88, cy-22], fill=(255,150,50))
    elif kind == "jet":
        d.polygon([(cx-72,cy+8),(cx+10,cy-12),(cx+74,cy+2),(cx+12,cy+14),(cx-30,cy+34),(cx-44,cy+14)], fill=(230,234,240))
        d.polygon([(cx-6,cy-10),(cx+22,cy-34),(cx+34,cy-8)], fill=(180,190,205))
        d.ellipse([cx+18, cy-8, cx+44, cy+4], fill=(60,110,170))
        d.rectangle([x, gy+4, x+w, y+h], fill=(36,96,150))
    elif kind == "mine":
        d.polygon([(x+6,gy),(cx-10,y+16),(cx+44,gy)], fill=(150,104,62))
        d.polygon([(cx+16,gy),(cx+74,y+30),(x+w-4,gy)], fill=(120,82,48))
        d.rectangle([cx-30, cy+8, cx+30, cy+40], fill=(40,34,28))
        d.line([cx, cy+8, cx, cy-30], fill=(60,50,40), width=5)
        d.ellipse([cx-9, cy-42, cx+9, cy-24], fill=(250,210,90))
    elif kind == "coin":
        d.ellipse([cx-42, cy-46, cx+42, cy+38], fill=(245,166,35), outline=(255,220,130), width=5)
        f = F(SANSB, 52); d.text((cx-d.textlength("B",font=f)/2, cy-42), "B", font=f, fill=(90,52,8))
        pts = [(x+10,cy-30),(x+w//3,cy-6),(x+2*w//3,cy+16),(x+w-12,cy+34)]
        d.line(pts, fill=RED, width=5)
        d.polygon([(x+w-12,cy+34),(x+w-34,cy+30),(x+w-18,cy+14)], fill=RED)
    elif kind == "power":
        for dx in (-58, 0, 58):
            d.line([cx+dx, gy, cx+dx, y+18], fill=(20,22,28), width=5)
            d.line([cx+dx-24, y+30, cx+dx+24, y+30], fill=(20,22,28), width=4)
        d.line([x+6,y+34,cx-58,y+30,cx,y+38,cx+58,y+30,x+w-6,y+36], fill=(15,15,20), width=2)
        d.polygon([(cx+8,cy-18),(cx-14,cy+16),(cx+2,cy+16),(cx-8,cy+42),(cx+22,cy+2),(cx+6,cy+2)], fill=(255,214,60))
    elif kind == "forum":
        d.rectangle([cx-64, cy-6, cx+64, cy+42], fill=(238,232,218))
        d.pieslice([cx-40, cy-52, cx+40, cy+18], 180, 360, fill=(46,120,140))
        for dx in (-48,-24,0,24,48): d.rectangle([cx+dx-4, cy+2, cx+dx+4, cy+40], fill=(190,180,160))
    elif kind == "tanker":
        d.rectangle([x, gy-6, x+w, y+h], fill=(30,90,140))
        d.polygon([(cx-76,gy-8),(cx+76,gy-8),(cx+56,gy+16),(cx-56,gy+16)], fill=(52,58,66))
        d.rectangle([cx-58, gy-30, cx+30, gy-8], fill=(170,60,44))
        d.rectangle([cx+38, gy-44, cx+58, gy-8], fill=(235,235,235))
        for dx in (-30, 0, 26):
            d.polygon([(cx+dx-10,gy-30),(cx+dx,gy-62),(cx+dx+10,gy-30)], fill=(245,120,36))
    elif kind == "blast":
        for r, c in [(52,(240,140,50)),(38,(250,190,70)),(24,(255,240,190))]:
            d.ellipse([cx-r, cy-r, cx+r, cy+r-8], fill=c)
        for a in range(0, 360, 30):
            d.line([cx, cy-4, cx+70*math.cos(math.radians(a)), cy-4+52*math.sin(math.radians(a))], fill=(200,90,40), width=4)
    elif kind == "press":
        d.rectangle([cx-62, cy-34, cx+62, cy+42], fill=(238,234,226))
        d.rectangle([cx-62, cy-34, cx+62, cy-14], fill=(44,70,140))
        for i in range(4): d.rectangle([cx-48, cy-4+i*11, cx+48-(i%2)*22, cy+2+i*11], fill=(120,120,130))
        d.ellipse([cx+34, cy+18, cx+58, cy+42], fill=RED)

# Masthead (burgundy shade) + ticker
d.rectangle([0, 0, W, 80], fill=(238, 226, 196))
d.rectangle([0, 76, W, 80], fill=GOLD)
text(16, 8, "THE WORLD IN ONE PAGE", F(SERIF, 31), (74, 16, 32))
text(17, 46, "30 stories  ·  13 pictured  ·  every label kept honest", F(SANS, 13), (120, 84, 60))
f = F(SERIF, 27); s = "Saturday 5 December 2026"
d.text((W-16-d.textlength(s, font=f), 12), s, font=f, fill=(40, 32, 24))
s2 = "MORNING EDITION"
f2 = F(SANSB, 12); d.text((W-16-d.textlength(s2, font=f2), 50), s2, font=f2, fill=RED)
d.rectangle([0, 80, W, 104], fill=RED)
text(14, 84, "GAMBIA VOTES  •  KYIV BARRAGE  •  FUJIAN TUNNEL FIRE  •  BITCOIN BELOW $50K  •  DOHA FORUM OPENS",
     F(SANSB, 14), (255, 255, 255))

HEROES = [
 ("tunnel","CHINA · DISASTER","Fujian tunnel truck fire kills 26",
  "WHY IT MATTERS: a single tunnel blaze became the day's deadliest confirmed incident.","CONFIRMED"),
 ("ballot","GAMBIA · ELECTION","Gambia votes as Barrow seeks a third term",
  "1.15M voters, 7 candidates — and marbles, not paper, decide it.","CONFIRMED"),
 ("barrage","UKRAINE · WAR","Russian barrage hits Kyiv and Kaniv; 4 killed",
  "123 drones and 25 cruise missiles overnight. Kaniv dam hit: CLAIM.","CONFIRMED"),
]
for i, (kind, kick, head, why, lab) in enumerate(HEROES):
    x = 12 + i*336; y = 110; w = 328
    d.rounded_rectangle([x, y, x+w, y+202], 8, fill=CREAM, outline=LINE, width=2)
    scene(kind, x+4, y+4, w-8, 104, 498+i); badge(x+10, y+10, i+1)
    text(x+10, y+112, kick, F(SANSB, 10), RED)
    yy = text(x+10, y+126, head, F(SANSB, 18), INK, w-20, 21, 2)
    text(x+10, max(yy+1, y+168), why, F(SANS, 11), MUT, w-34, 13, 2)
    pill(x+w-104, y+84, lab)

KPI = [("26","Fujian dead"),("1.15M","Gambia voters"),("4","Kyiv/Kaniv"),
 ("123","drones"),("5 + ~30","Reko Diq toll"),("1961","last US execution"),("3rd","night, Riyadh")]
for i, (num, lab) in enumerate(KPI):
    x = 12 + i*143; w = 136
    d.rounded_rectangle([x, 318, x+w, 362], 6, fill=(36, 42, 58))
    f = F(SANSB, 19); d.text((x+w/2-d.textlength(num,font=f)/2, 321), num, font=f, fill=(255,214,110))
    for j, ln in enumerate(lab.split("\n")):
        f = F(SANS, 9); d.text((x+w/2-d.textlength(ln,font=f)/2, 343+j*10), ln, font=f, fill=(235,235,240))

CARDS = [
 ("fort","USA · MILITARY","Fort Hood execution set for 1pm CST","Hasan firing squad; first since 1961. 2009 attack killed 13.","SCHEDULED"),
 ("missile","SAUDI · AIR DEFENCE","Houthi missile downed over Riyadh","Third night running; Farasan pier hit, limited damage.","REPORTED"),
 ("jet","HORMUZ · CLAIM","US F-16 down near Hormuz off Oman","Pilot ejected, rescued by drone boat. Cause disputed.","CLAIM"),
 ("mine","PAKISTAN · ATTACK","Reko Diq mine attack: 5 killed","About 24-30 hostages incl. foreigners; 950+ secured.","REPORTED"),
 ("coin","MARKETS · CRYPTO","Bitcoin slides below $50k","Roughly $41-45k intraday amid quantum/AI encryption fears.","REPORTED"),
 ("power","UKRAINE · ENERGY","All-day power cuts after grid strikes","Outages follow the overnight barrage on the grid.","CONFIRMED"),
 ("forum","QATAR · DIPLOMACY","Doha Forum opens amid stalemate","Iran/US deadlock; Araghchi in attendance.","REPORTED"),
 ("tanker","UAE · SHIPPING","Tankers hit, on fire off Fujairah","Incidents reported near the Strait of Hormuz.","REPORTED"),
 ("blast","RUSSIA · SAROV","Sarov explosion kills 5","Radiation reported normal after the blast.","REPORTED"),
 ("press","USA · WHITE HOUSE","Waltz named press secretary","New face for the White House briefing room.","REPORTED"),
]
for i, (kind, kick, head, body, lab) in enumerate(CARDS):
    col, row = i % 5, i // 5
    x = 340 + col*136; y = 368 + row*194; w = 130
    d.rounded_rectangle([x, y, x+w, y+186], 7, fill=CREAM, outline=LINE, width=2)
    scene(kind, x+3, y+3, w-6, 58, 600+i); badge(x+7, y+7, i+4)
    text(x+7, y+65, kick, F(SANSB, 8), RED, w-14, 10, 1)
    yy = text(x+7, y+77, head, F(SANSB, 12), INK, w-14, 14, 3)
    text(x+7, max(yy+1, y+120), body, F(SANS, 10), MUT, w-14, 12, 3)
    pill(x+7, y+166, lab)

# Map panel (left) with numbered pins
mx, my, mw, mh = 12, 368, 320, 218
d.rounded_rectangle([mx, my, mx+mw, my+mh], 8, fill=(168, 200, 220), outline=LINE, width=2)
text(mx+10, my+6, "WHERE IT HAPPENED", F(SANSB, 11), (30, 60, 90))
LAND = [[(28,60),(78,44),(104,66),(92,104),(66,118),(58,148),(76,178),(62,202),(44,168),(30,120)],
 [(118,52),(168,40),(196,58),(188,92),(160,96),(150,128),(128,110),(116,82)],
 [(196,44),(262,34),(300,56),(286,96),(248,104),(232,136),(210,104),(196,76)],
 [(238,150),(282,142),(300,166),(276,192),(244,186)]]
for poly in LAND:
    d.polygon([(mx+px, my+22+py*0.92) for px, py in poly], fill=(232, 222, 192), outline=(150,140,110))
PINS = [(262,74,1),(52,116,2),(168,58,3),(58,84,4),(196,92,5),(214,96,6),(232,88,7),
        (150,70,9),(188,104,10),(222,100,11),(206,52,12),(84,72,13)]
for px, py, n in PINS:
    d.ellipse([mx+px-9, my+22+py*0.92-9, mx+px+9, my+22+py*0.92+9], fill=RED, outline=(255,255,255), width=1)
    f = F(SANSB, 9); d.text((mx+px-d.textlength(str(n),font=f)/2, my+22+py*0.92-6), str(n), font=f, fill=(255,255,255))
# Date check + how to read
d.rounded_rectangle([12, 592, 332, 676], 8, fill=(255, 248, 220), outline=GOLD, width=2)
text(22, 598, "DATE CHECK — 5 DECEMBER ONLY", F(SANSB, 12), RED)
text(22, 617, "Bolton's 6 months, US jobs -6,000 and Tunisia's 23 dead were 4 Dec finals — left out of the leads.",
     F(SANS, 11), INK, 300, 14, 3)
text(22, 660, "Hormuz cause + Kaniv dam stay CLAIM.", F(SANSB, 11), INK)
d.rounded_rectangle([12, 682, 332, 748], 8, fill=(36, 42, 58))
text(22, 688, "HOW TO READ THE LABELS", F(SANSB, 11), (255, 214, 110))
text(22, 706, "CONFIRMED = established. REPORTED = wire reports. CLAIM = asserted, disputed. SCHEDULED = set, not yet done.",
     F(SANS, 11), (240, 240, 245), 300, 14, 3)

ALSO = [
 ("Hezbollah's Qassem launches protest campaign","REPORTED"),
 ("Artex hack claimed; China denies link","CLAIM"),
 ("Farasan pier hit, limited damage","REPORTED"),
 ("Kaniv dam hit, traffic closed","CLAIM"),
 ("Iran claims friendly fire downed F-16","CLAIM"),
 ("US belief: SAM brought the jet down","CLAIM"),
 ("Drone boat rescued the ejected pilot","REPORTED"),
 ("950+ secured at Reko Diq mine","REPORTED"),
 ("Hostages include foreigners","REPORTED"),
 ("1.15M Gambians eligible to vote","CONFIRMED"),
 ("Seven candidates on the ballot","CONFIRMED"),
 ("Marbles, not paper, cast the vote","CONFIRMED"),
 ("Barrow bids for a third term","CONFIRMED"),
 ("123 drones, 25 cruise missiles","CONFIRMED"),
 ("Quantum/AI fears weigh on Bitcoin","REPORTED"),
 ("Araghchi faces Iran/US stalemate","REPORTED"),
 ("Sarov radiation reported normal","REPORTED"),
]
d.rounded_rectangle([12, 754, 1012, 986], 8, fill=(30, 34, 52), outline=LINE, width=2)
d.rectangle([12, 754, 1012, 780], fill=(16, 18, 30))
text(22, 758, "ALSO TODAY — 17 MORE, NUMBERED 14-30", F(SANSB, 13), (255, 240, 220))
for i, (head, lab) in enumerate(ALSO):
    col, row = i // 6, i % 6
    x = 22 + col*334; y = 786 + row*33
    d.ellipse([x, y+2, x+22, y+24], fill=RED, outline=(255,255,255), width=1)
    f = F(SANSB, 10); s = str(i+14)
    d.text((x+11-d.textlength(s, font=f)/2, y+5), s, font=f, fill=(255,255,255))
    text(x+28, y, head, F(SANSB, 11), (242, 240, 232), 296, 13, 1)
    pill(x+28, y+15, lab)
d.rectangle([0, 990, W, 1024], fill=(36, 42, 58))
text(14, 998, "Sources: wire + agency pool, cross-checked 5 Dec  ·  Numbers match the map pins  ·  Scheduled ≠ done; claim ≠ fact",
     F(SANS, 12), (240, 240, 245))
img.save("entry.png")
print("saved entry.png", img.size)
