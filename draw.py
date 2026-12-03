#!/usr/bin/env python3
"""THE THURSDAY BRIEF — news-image-20261203 v1. PIL composition, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont, ImageOps
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PAN = os.path.join(BASE, "panels")
W = H = 1024
PAPER = (244, 235, 216); CARD = (251, 246, 234); INK = (27, 42, 65)
RUST = (179, 64, 42); OCHRE = (201, 138, 43); TEAL = (46, 110, 106)
MUTED = (107, 98, 80); LINE = (216, 201, 168); CREAM_TXT = (250, 244, 228)

FDIR = "/usr/share/fonts/truetype/noto/"
def F(name, size): return ImageFont.truetype(FDIR + name, size)
SERIF_BLK = "NotoSerifDisplay-Black.ttf"; SERIF_B = "NotoSerif-Bold.ttf"
SERIF_R = "NotoSerif-Regular.ttf"; SERIF_SB = "NotoSerif-SemiBold.ttf"
SANS_B = "NotoSans-Bold.ttf"; SANS_SB = "NotoSans-SemiBold.ttf"
SANS_R = "NotoSans-Regular.ttf"; SANS_M = "NotoSans-Medium.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(text, font): return d.textlength(text, font=font)
def center(text, font, y, fill=INK):
    d.text((W / 2 - tw(text, font) / 2, y), text, font=font, fill=fill)
def rule(x0, x1, y, fill=INK, wdt=1): d.line([(x0, y), (x1, y)], fill=fill, width=wdt)
def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tw(t, font) <= maxw: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines
def para(text, font, x, y, maxw, lh, fill=INK, maxlines=None):
    lines = wrap(text, font, maxw)
    if maxlines: lines = lines[:maxlines]
    for i, ln in enumerate(lines): d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + len(lines) * lh
def badge(x, y, text, fill):
    f = F(SANS_B, 8); wdt = tw(text, f) + 10
    d.rounded_rectangle([x, y, x + wdt, y + 13], 3, fill=fill)
    d.text((x + 5, y + 2), text, font=f, fill=CREAM_TXT)
    return x + wdt

MX = 28; CW = W - 2 * MX

# ---------- masthead ----------
f_kick = F(SANS_B, 10)
d.text((MX, 20), "WORLD NEWS IN ONE IMAGE", font=f_kick, fill=RUST)
r = "EVERY DATE CHECKED"
d.text((W - MX - tw(r, f_kick), 20), r, font=f_kick, fill=RUST)
rule(MX, W - MX, 36, INK, 2)
center("THE THURSDAY BRIEF", F(SERIF_BLK, 58), 40)
center("Thursday, 3 December 2026", F(SERIF_SB, 17), 102, fill=RUST)
rule(MX, W - MX, 128, INK, 2); rule(MX, W - MX, 132, INK, 1)
center("Kyiv counts its dead · Kim's train rolls home · Washington calls the UN Lebanon report biased", F(SERIF_R, 15), 140)
rule(MX, W - MX, 164, LINE, 1)
center("31 STORIES   ·   6 REGIONS   ·   20+ NAMED SOURCES   ·   8 WRONG-DATE STORIES EXCLUDED (SEE DATE CHECK)", F(SANS_B, 10.5), 169)
rule(MX, W - MX, 186, LINE, 1)

# ---------- Thursday clock ----------
d.rectangle([MX, 192, W - MX, 220], fill=INK)
clock = [("ALL DAY", "Kim due home — Seoul intelligence"), ("IST", "Rajya Sabha votes on 850-seat plan"),
         ("14:00Z", "Gukesh must-win Game 8"), ("WASHINGTON", "Epstein bill awaits signature"),
         ("MARKETS", "Brent ~$95 — $100 watch")]
f_ct = F(SANS_B, 8.5); f_cv = F(SANS_M, 8.5); cx = MX + 10
for t, v in clock:
    d.text((cx, 197), t, font=f_ct, fill=OCHRE); cx += tw(t, f_ct) + 5
    d.text((cx, 197), v, font=f_cv, fill=CREAM_TXT); cx += tw(v, f_cv) + 13

# ---------- leads ----------
LY = 226; IH = 108
colw = (CW - 2 * 16) // 3
def lead_pic(fname, band, focus):
    im = Image.open(os.path.join(PAN, fname)).convert("RGB")
    w_, h_ = im.size
    im = im.crop((0, int(band[0] * h_), w_, int(band[1] * h_)))
    return ImageOps.fit(im, (colw, IH), method=Image.LANCZOS, centering=focus)
leads = [
 dict(pic=lead_pic("media-generation-panel-kyiv-0-d27fd4e0-4d21-460f-a8ac-cba91e85576a.webp", (0.02, 0.98), (0.5, 0.5)),
      kick="EUROPE · UKRAINE", head="KYIV'S LONGEST NIGHT",
      body="Wednesday's drone waves left 8 dead in Kyiv (Zelenskyy); Thursday's toll: 24 across Ukraine (officials). German embassy windows shattered, no staff hurt; Kharkiv: 6 dead.",
      src="Reuters · Ukrainian officials", badge=("OFFICIAL TOLL", RUST)),
 dict(pic=lead_pic("media-generation-panel-train-0-8d4f6e38-85d5-47f7-ae43-e75389991753.webp", (0.28, 0.96), (0.45, 0.6)),
      kick="ASIA · CHINA–NORTH KOREA", head="THE TRAIN ROLLS HOME",
      body="Kim left Beijing Wednesday; Seoul intelligence expects him home Thursday. First state visit since 1982 — KCNA hails “most special, sincere and durable” ties; no signed deal reported.",
      src="Yonhap · Bloomberg · KCNA", badge=("REPORTED", TEAL)),
 dict(pic=lead_pic("media-generation-panel-un-0-37515882-9076-43cb-9379-1c2b47316583.webp", (0.02, 0.98), (0.5, 0.42)),
      kick="MIDDLE EAST · LEBANON", head="THE REPORT NOBODY ACCEPTS",
      body="UN (Tue): reasonable grounds Israel and Hezbollah committed war crimes; 3,798 killed Mar–Jun. Thursday: Washington calls it biased, Israel rejects it, Lebanon weighs the ICC.",
      src="OHCHR · Reuters · US State Dept", badge=("FINDINGS DISPUTED", OCHRE)),
]
for i, L in enumerate(leads):
    x = MX + i * (colw + 16)
    img.paste(L["pic"], (x, LY))
    d.rectangle([x, LY, x + colw, LY + IH], outline=INK, width=1)
    y = LY + IH + 6
    d.text((x, y), L["kick"], font=F(SANS_B, 9), fill=RUST); y += 13
    y = para(L["head"], F(SERIF_B, 16.5), x, y, colw, 18, maxlines=2); y += 2
    y = para(L["body"], F(SANS_R, 10.3), x, y, colw, 13, maxlines=4); y += 3
    bx = badge(x, y, L["badge"][0], L["badge"][1])
    d.text((bx + 6, y + 2), L["src"], font=F(SANS_M, 7.8), fill=MUTED)
rule(MX, W - MX, 456, LINE, 1)

# ---------- cards ----------
sheet = Image.open(os.path.join(PAN, "media-generation-panel-cards-0-28be0012-f8ce-44ed-92a5-29be3314f603.webp")).convert("RGB")
SW, SH = sheet.size
cells = {"parliament": (0.045, 0.070, 0.315, 0.420), "tanker": (0.365, 0.070, 0.635, 0.420),
 "boat": (0.685, 0.070, 0.955, 0.420), "chess": (0.045, 0.490, 0.315, 0.905),
 "flood": (0.365, 0.490, 0.635, 0.905), "gate": (0.685, 0.490, 0.955, 0.905)}
def cell(name, tw_, th_):
    a, b, c, e = cells[name]
    return ImageOps.fit(sheet.crop((int(a*SW), int(b*SH), int(c*SW), int(e*SH))), (tw_, th_), method=Image.LANCZOS)
CY = 462; cardw = (CW - 3 * 10) // 4; cardh = 74
cards = [
 ("parliament", "ASIA · INDIA", "850 SEATS: VOTE TODAY", "Rajya Sabha votes Thu: 550→850 seats, 33% women's quota. Needs 163 of 244.", "Jagran · HT"),
 (None, "AMERICAS · USA", "EPSTEIN BILL AWAITS A PEN", "Senate unanimous Wed (House 419–4 Tue). Survivors press Trump to sign; DOJ opposes.", "AP · Congress"),
 ("tanker", "ENERGY · HORMUZ", "BRENT $95, $100 IN SIGHT", "IRGC claims 2 more mine strikes (unverified). Brent $95.33 Wed; $100 seen by year-end.", "WSJ · Reuters"),
 (None, "AFRICA · SOUTH AFRICA", "122 BODIES, FAKE ASHES", "Police confirm funeral-fraud probe: families given fake ashes. 30 identified; DNA tests under way.", "SAPS · Cape Times"),
 ("boat", "AFRICA · MAURITANIA", "BARGNY MOURNS", "224 dead in Tuesday's capsize. Counts conflict — 118 bodies recovered, survivors repatriated.", "BBC · El País"),
 (None, "AMERICAS · BUSINESS", "AFTER THE ORACLE", "Warren Buffett died Tuesday, 96. Tributes pour in Thursday; 99% of his fortune to charity by 2034.", "Berkshire · Reuters"),
 ("gate", "EUROPE · ESTONIA", "THE GATE STAYS SHUT", "Day 3 of closed crossings after GRU-blamed sabotage. NATO split Wed on drone shootdowns.", "KAPO · Reuters"),
 (None, "TECH · IRAN–USA", "“SPOILS OF WAR”", "Iran: seized Starlink gear is lawful spoils. SpaceX denies drone claim; no Kuwait link shown.", "WaPo · SpaceX"),
 ("flood", "AMERICAS · CALIFORNIA", "THE CLEANUP BEGINS", "Tuesday's Level-4 storm pushes inland. Ventura recovery under way; damage counts rise.", "NWS · AP"),
 (None, "MIDDLE EAST · WEST BANK", "CONDEMNATION WIDENS", "Pope Leo (Wed): church arson “racist and anti-Christian”. Condemnation widens Thursday.", "Vatican · Reuters"),
 ("chess", "SPORT · CHESS", "MUST-WIN THURSDAY", "Sindarov leads 4.5–2.5 after an 8-second escape. Game 8, 14:00Z: Gukesh must win.", "FIDE"),
 (None, "MARKETS · GLOBAL", "RECORDS AND RED INK", "FTSE record 10,924 Wed; Sensex −852. RBI decides Fri; rupee 93.12/$.", "WSJ · BSE · Reuters"),
]
for i, (pic, kick, head, body, src) in enumerate(cards):
    cx = MX + (i % 4) * (cardw + 10); cy = CY + (i // 4) * (cardh + 6)
    d.rounded_rectangle([cx, cy, cx + cardw, cy + cardh], 5, fill=CARD, outline=LINE, width=1)
    tx = cx + 8
    if pic:
        img.paste(cell(pic, 62, 58), (cx + 7, cy + 8))
        d.rectangle([cx + 7, cy + 8, cx + 69, cy + 66], outline=INK, width=1)
        tx = cx + 75
    twd = cx + cardw - 7 - tx
    d.text((tx, cy + 5), kick, font=F(SANS_B, 7.3), fill=RUST)
    y = para(head, F(SERIF_B, 11), tx, cy + 15, twd, 12.5, maxlines=2)
    para(body, F(SANS_R, 8.4), tx, y + 1, twd, 10.2, maxlines=3)
    d.text((tx, cy + cardh - 11), src, font=F(SANS_M, 6.8), fill=MUTED)

# ---------- map + numbers ----------
MY = CY + 3 * cardh + 2 * 6 + 8
rule(MX, W - MX, MY - 4, LINE, 1)
d.text((MX, MY), "WHERE IT HAPPENED", font=F(SANS_B, 10), fill=RUST)
MAPX, MAPY, MAPW, MAPH = MX, MY + 15, 612, 92
d.rounded_rectangle([MAPX, MAPY, MAPX + MAPW, MAPY + MAPH], 5, fill=(238, 228, 202), outline=LINE, width=1)
def mx(lon): return MAPX + (lon + 180) / 360 * MAPW
def my(lat): return MAPY + (78 - lat) / 126 * MAPH
LAND = (196, 178, 140)
polys = [
 [(-168,66),(-158,58),(-152,60),(-140,60),(-135,57),(-130,54),(-125,49),(-124,42),(-120,34),(-114,29),(-110,24),(-105,20),(-97,16),(-94,17),(-90,14),(-86,13),(-83,9),(-79,9),(-77,7),(-80,9),(-83,15),(-87,16),(-88,21),(-90,21),(-91,19),(-97,16),(-97,26),(-93,30),(-89,30),(-84,30),(-81,26),(-80,32),(-76,35),(-74,40),(-70,42),(-66,45),(-60,46),(-65,50),(-60,52),(-64,60),(-68,58),(-78,62),(-85,66),(-95,69),(-110,68),(-125,71),(-140,70),(-168,66)],
 [(-79,9),(-77,7),(-80,-3),(-81,-6),(-77,-12),(-70,-18),(-70,-23),(-70,-30),(-72,-38),(-74,-46),(-74,-52),(-69,-55),(-66,-55),(-68,-50),(-65,-45),(-62,-39),(-58,-34),(-52,-33),(-48,-28),(-41,-23),(-39,-17),(-35,-9),(-35,-6),(-44,-3),(-50,0),(-52,5),(-60,8),(-68,10),(-72,12),(-77,7),(-79,9)],
 [(-17,15),(-16,21),(-13,27),(-10,31),(-6,35),(3,37),(10,37),(11,34),(20,32),(30,31),(33,28),(35,24),(38,22),(40,15),(43,12),(48,11),(51,12),(51,10),(46,5),(41,-2),(40,-10),(36,-18),(33,-26),(28,-33),(20,-35),(17,-32),(14,-22),(12,-15),(13,-5),(9,0),(9,4),(-7,4),(-12,8),(-17,15)],
 [(-9,43),(-9,37),(-6,36),(-2,37),(3,39),(3,42),(7,44),(10,44),(12,44),(14,42),(16,40),(16,38),(15,40),(12,44),(10,44),(8,44),(7,44),(0,46),(-2,44),(-1,44),(-2,49),(0,49),(2,51),(5,53),(8,55),(8,57),(10,59),(5,58),(5,60),(10,59),(18,56),(21,55),(24,58),(28,59),(30,60),(28,66),(25,66),(21,65),(18,60),(12,56),(8,57),(5,53),(2,51),(0,49),(-5,48),(-2,50),(-5,50),(-3,53),(-5,55),(-3,58),(-8,55),(-10,52),(-6,50),(-9,43)],
 [(-5,50),(-3,53),(-5,55),(-3,58),(-5,58),(-8,55),(-10,52),(-6,50),(-5,50)],
 [(28,41),(30,46),(28,41),(23,40),(22,37),(23,36),(28,37),(30,36),(36,36),(36,33),(34,31),(35,29),(39,21),(43,12),(48,11),(55,17),(59,22),(57,26),(56,27),(51,28),(50,29),(48,30),(50,26),(54,24),(58,23),(61,25),(66,25),(72,20),(72,19),(76,10),(77,8),(80,13),(80,15),(84,19),(88,22),(92,22),(94,17),(98,16),(100,7),(103,1),(104,8),(106,9),(109,12),(106,20),(108,21),(110,20),(114,22),(118,25),(120,27),(122,30),(120,32),(122,37),(126,38),(122,38),(119,35),(122,37),(126,40),(130,42),(132,43),(135,45),(138,46),(140,48),(142,50),(140,53),(142,55),(140,60),(150,60),(156,52),(160,55),(162,60),(158,62),(170,66),(178,66),(178,68),(160,70),(140,72),(120,73),(105,77),(90,75),(75,72),(60,69),(45,68),(35,67),(32,70),(30,60),(28,59),(30,60),(32,55),(30,50),(28,46),(28,41)],
 [(130,31),(133,34),(137,35),(140,36),(141,40),(141,43),(143,44),(145,44),(142,42),(140,38),(136,35),(132,33),(130,31)],
 [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(129,-32),(132,-32),(135,-35),(138,-36),(140,-38),(145,-38),(147,-38),(150,-37),(153,-32),(153,-27),(151,-24),(149,-20),(146,-19),(143,-15),(142,-11),(142,-14),(141,-17),(136,-15),(136,-12),(132,-11),(130,-12),(126,-14),(122,-17),(117,-20),(113,-22)],
 [(100,0),(104,1),(107,-2),(110,-3),(114,-3),(118,-2),(120,-1),(117,0),(113,1),(109,1),(104,1),(100,0)],
 [(95,5),(100,0),(104,-3),(106,-6),(103,-4),(98,2),(95,5)],
 [(131,-1),(136,-2),(141,-3),(146,-6),(150,-9),(147,-9),(142,-8),(137,-7),(132,-4),(131,-1)],
]
for p in polys: d.polygon([(mx(lon), my(lat)) for lon, lat in p], fill=LAND, outline=(150, 132, 96))
pins = [(30.5,50.4,"Kyiv",5,3),(28.2,59.4,"Narva",-32,-7),(125.7,39.0,"Pyongyang",4,-3),
        (35.9,33.9,"Lebanon",-8,-11),(35.2,31.9,"West Bank",-46,4),(51.4,35.7,"Tehran",5,-7),
        (56.3,26.5,"Hormuz",5,3),(77.2,28.6,"Delhi",4,-4),(72.9,19.1,"",0,0),
        (-17.0,20.9,"Nouadhibou",-52,-3),(18.4,-33.9,"Cape Town",4,-3),
        (-77.0,38.9,"Washington",4,-3),(-95.9,41.3,"Omaha",-30,-7),(-119.4,37.2,"California",-46,1)]
f_pin = F(SANS_B, 7)
for lon, lat, name, dx, dy in pins:
    x, y = mx(lon), my(lat)
    d.ellipse([x-2.6, y-2.6, x+2.6, y+2.6], fill=RUST, outline=CREAM_TXT, width=1)
    if name: d.text((x + dx, y + dy), name, font=f_pin, fill=INK)

BX = MAPX + MAPW + 12; BW = W - MX - BX
d.rounded_rectangle([BX, MAPY, BX + BW, MAPY + MAPH], 5, fill=INK)
d.text((BX + 10, MAPY + 6), "THURSDAY IN NUMBERS", font=F(SANS_B, 9.5), fill=OCHRE)
nums = [("24", "killed in Ukraine (officials)"), ("3,798", "Lebanon war dead, Mar–Jun (UN)"),
        ("224", "dead in the Mauritania boat"), ("122", "bodies in the Cape Town probe"),
        ("163", "votes India govt needs today"), ("$95.33", "Brent Wednesday settle"),
        ("4.5–2.5", "Sindarov leads Gukesh")]
ny = MAPY + 20
for n, t in nums:
    d.text((BX + 10, ny), n, font=F(SERIF_B, 10.5), fill=CREAM_TXT)
    d.text((BX + 68, ny + 1), t, font=F(SANS_R, 8), fill=CREAM_TXT)
    ny += 10.5

# ---------- briefs ----------
BY = MAPY + MAPH + 10
rule(MX, W - MX, BY - 4, LINE, 1)
d.text((MX, BY), "THE BRIEFS", font=F(SANS_B, 10), fill=RUST)
briefs = [
 "Sir Michael Caine, 93, died Tuesday; Nolan and Jackman lead Thursday's tributes. — BBC",
 "Spotify Wrapped 2026 is out: “Audio Twin” matches listeners across borders. — MacRumors",
 "Chinese cuisine joins UNESCO's intangible heritage list (1 Dec). — UNESCO",
 "Canada: hackers breached Global Affairs' export-control system; data stolen. — Ottawa",
 "FTSE closed at a record 10,924.10 Wednesday; S&P 500 at 7,401.26. — WSJ",
 "Nvidia's Huang tells US lawmakers some AI chips were diverted to China. — Reuters",
 "EIA: US crude stocks +3.3M barrels, capping the oil rally. — EIA",
 "Lebanon's DPM Mitri: ICC jurisdiction is “a subject of public debate.” — Reuters",
 "Xi–Trump G20 meeting expected mid-December in Miami frames Kim's trip. — Reuters",
 "Bargny families await the boat's dead; 118 bodies recovered so far. — BBC · El País",
 "Sindarov survived Game 7 with 8 seconds on his clock. — FIDE",
 "Unsigned and unvetoed, the Epstein bill becomes law in 10 days (excl. Sundays). — Congress",
 "Estonia: 14 Nov Threod arson attempt blamed on the GRU; 8 detained. — KAPO",
 "Cape Town: 30 of 122 bodies identified; DNA tests under way. — SAPS",
 "Ventura search for a missing 72-year-old becomes a recovery effort. — officials",
 "Death Valley logs its wettest December on record — on day one. — NWS",
]
bcolw = (CW - 3 * 14) // 4
for i, b in enumerate(briefs):
    x = MX + (i % 4) * (bcolw + 14); y = BY + 15 + (i // 4) * 27
    d.text((x, y), f"{i+1}", font=F(SERIF_B, 11), fill=RUST)
    para(b, F(SANS_R, 8.4), x + 16, y + 1, bcolw - 16, 10.2, maxlines=3)

# ---------- date check ----------
DY = BY + 15 + 4 * 27 + 3
d.rounded_rectangle([MX, DY, W - MX, DY + 40], 5, fill=RUST)
d.text((MX + 10, DY + 5), "DATE CHECK — NOT THURSDAY'S NEWS, SO NOT IN THIS PAPER:", font=F(SANS_B, 9.5), fill=CREAM_TXT)
dc = ("Myanmar bus crash (29 Nov) · MSF Gaza clinic strike (27 Nov) · “slopaganda” word of the year (30 Nov) · "
      "Alaska tsunami warning (29–30 Nov) · Kim's arrival, Buffett & Caine deaths (1 Dec — Thursday brings tributes, not the deaths)")
para(dc, F(SANS_R, 8.8), MX + 10, DY + 19, CW - 20, 10.5, fill=CREAM_TXT, maxlines=2)

# ---------- footer ----------
FY = DY + 46
rule(MX, W - MX, FY, INK, 1)
foot = ("Compiled Thursday 3 December 2026 from Reuters, AP, BBC, OHCHR, Yonhap, Bloomberg, WSJ and official statements. "
        "Every story is framed by its Thursday development; disputed figures are attributed. Illustrations are editorial artwork, not photographs.")
para(foot, F(SANS_R, 8.2), MX, FY + 4, CW, 10, fill=MUTED, maxlines=2)

out = os.path.join(BASE, "entry.png")
img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG).save(out, "PNG", optimize=True)
print("saved", out, os.path.getsize(out), "bytes; footer ends ~", FY + 24)
