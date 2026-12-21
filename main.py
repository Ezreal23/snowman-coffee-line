#!/usr/bin/env python3
"""One image: a snowman patiently waiting in line for hot coffee.

Programmatic drawing with Pillow at 2x supersampling, downscaled to a
deterministic 1024x1024 PNG at /output/entry.png. No network, no raster assets.
The gag in one glance: the last customer in the queue is made of snow, coin
ready, nose drooping toward the steam, quietly melting into a puddle while
he waits his turn like everyone else.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

SS = 2
W = H = 1024
OUT = os.environ.get("ENTRY_OUT", "/output/entry.png")

INK = (59, 42, 32)
CREAM = (249, 231, 200)
WALL2 = (243, 211, 165)
FLOOR = (176, 122, 79)
FLOOR2 = (158, 106, 66)
SNOW = (255, 253, 250)
SNOW_SHADE = (205, 226, 242)
ICE = (168, 209, 236)
RED = (214, 64, 55)
RED_D = (178, 44, 40)
TEAL = (38, 128, 128)
TEAL_D = (27, 99, 102)
MUSTARD = (232, 164, 52)
SKIN = (246, 195, 154)
SKIN2 = (198, 138, 96)
BROWN = (110, 72, 44)
GOLD = (250, 197, 66)
BOARD = (43, 62, 58)


def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size * SS)
    return ImageFont.load_default()


img = Image.new("RGB", (W * SS, H * SS), CREAM)
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return [x * SS for x in v]


def ell(box, fill, outline=None, width=5):
    d.ellipse(sc(box), fill=fill, outline=outline, width=width * SS if outline else 1)


def circ(cx, cy, r, fill, outline=None, width=5):
    ell([cx - r, cy - r, cx + r, cy + r], fill, outline, width)


def rrect(box, rad, fill, outline=None, width=5):
    d.rounded_rectangle(sc(box), radius=rad * SS, fill=fill, outline=outline,
                        width=width * SS if outline else 1)


def rect(box, fill, outline=None, width=5):
    d.rectangle(sc(box), fill=fill, outline=outline, width=width * SS if outline else 1)


def poly(pts, fill, outline=None, width=5):
    d.polygon(sc([c for p in pts for c in p]), fill=fill)
    if outline:
        d.line(sc([c for p in pts + [pts[0]] for c in p]), fill=outline,
               width=width * SS, joint="curve")


def line(pts, fill, width=6):
    d.line(sc([c for p in pts for c in p]), fill=fill, width=width * SS, joint="curve")
    for x, y in (pts[0], pts[-1]):
        circ(x, y, width / 2, fill)


def arc(box, a0, a1, fill, width=6):
    d.arc(sc(box), a0, a1, fill=fill, width=width * SS)


def text(cx, cy, s, size, fill, anchor="mm"):
    d.text((cx * SS, cy * SS), s, font=font(size), fill=fill, anchor=anchor)


def steam(x, y, h=110, amp=16, width=9, alpha=210):
    pts = []
    for i in range(41):
        t = i / 40
        pts.append((x + math.sin(t * math.pi * 2.2) * amp * (0.4 + t), y - t * h))
    line(pts, (255, 255, 255, alpha), width)


def cup(cx, cy, w=64, h=78, sleeve=RED, lid=True):
    """Takeaway paper cup centred at (cx, cy)."""
    poly([(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2),
          (cx + w * 0.36, cy + h / 2), (cx - w * 0.36, cy + h / 2)], SNOW, INK, 5)
    poly([(cx - w * 0.46, cy - h * 0.12), (cx + w * 0.46, cy - h * 0.12),
          (cx + w * 0.41, cy + h * 0.24), (cx - w * 0.41, cy + h * 0.24)], sleeve, INK, 4)
    if lid:
        rrect([cx - w / 2 - 5, cy - h / 2 - 14, cx + w / 2 + 5, cy - h / 2 + 4], 7, (238, 226, 205), INK, 4)
    # little heart on the sleeve
    circ(cx - 7, cy + 2, 8, SNOW)
    circ(cx + 7, cy + 2, 8, SNOW)
    poly([(cx - 14, cy + 5), (cx + 14, cy + 5), (cx, cy + 22)], SNOW)


# ---------------------------------------------------------------- background
for i in range(64):  # warm wall gradient
    t = i / 63
    c = tuple(int(CREAM[k] + (WALL2[k] - CREAM[k]) * t) for k in range(3))
    rect([0, i * 860 / 64, W, (i + 1) * 860 / 64 + 1], c)
rect([0, 860, W, H], FLOOR)
for i, y in enumerate(range(886, H, 34)):  # floor planks
    line([(0, y), (W, y)], FLOOR2, 4)
for x in range(60, W, 170):
    line([(x, 862), (x - 46, H)], FLOOR2, 4)
rect([0, 848, W, 864], BROWN)  # skirting

# window: cold blue night + snow outside, warm cafe inside
rrect([36, 56, 308, 336], 18, (58, 92, 138), BROWN, 12)
circ(252, 116, 30, (250, 240, 200))
circ(240, 108, 27, (58, 92, 138))
for x, y, r in [(80, 100, 6), (140, 150, 8), (210, 190, 6), (95, 225, 7), (170, 275, 8),
                (255, 250, 6), (70, 300, 6), (225, 300, 7), (120, 80, 5), (285, 170, 6)]:
    circ(x, y, r, (255, 255, 255, 230))
ell([44, 262, 205, 332], (232, 242, 252))
ell([125, 288, 302, 332], (245, 250, 255))
line([(172, 56), (172, 336)], BROWN, 10)
line([(36, 196), (308, 196)], BROWN, 10)
rrect([36, 56, 308, 336], 18, None, BROWN, 12)

# wall clock: he has been waiting a while
circ(428, 148, 56, SNOW, BROWN, 9)
for a in range(0, 360, 30):
    x1 = 428 + 42 * math.cos(math.radians(a)); y1 = 148 + 42 * math.sin(math.radians(a))
    x2 = 428 + 49 * math.cos(math.radians(a)); y2 = 148 + 49 * math.sin(math.radians(a))
    line([(x1, y1), (x2, y2)], INK, 4)
line([(428, 148), (428, 114)], INK, 7)
line([(428, 148), (458, 162)], RED, 7)
circ(428, 148, 7, INK)

# hanging lamps
for lx in (535,):
    line([(lx, 0), (lx, 74)], INK, 5)
    poly([(lx - 42, 116), (lx + 42, 116), (lx + 18, 72), (lx - 18, 72)], TEAL_D, INK, 5)
    circ(lx, 122, 13, (255, 214, 110))
    ell([lx - 70, 116, lx + 70, 300], (255, 214, 110, 34))

# menu board
rrect([612, 58, 986, 288], 16, BOARD, BROWN, 12)
text(799, 112, "HOT COFFEE", 46, (255, 240, 205))
line([(662, 148), (936, 148)], (255, 240, 205, 160), 4)
# chalk cup doodle + price lines
poly([(688, 190), (742, 190), (736, 238), (694, 238)], None, (255, 240, 205), 5)
arc([736, 196, 766, 230], -80, 80, (255, 240, 205), 5)
steam(705, 182, 34, 6, 5, 200)
steam(728, 182, 34, 6, 5, 200)
text(872, 196, "LATTE   $3", 30, (255, 240, 205))
text(872, 240, "COCOA  $3", 30, (255, 240, 205))

# ------------------------------------------------------------- counter+barista
# barista behind the counter, smiling, holding the steaming cup out
circ(902, 372, 26, (74, 48, 36))                      # hair bun
circ(892, 438, 60, SKIN2, INK, 5)                    # head
arc([832, 378, 952, 470], 180, 360, (74, 48, 36), 34)  # hair cap
circ(870, 442, 6, INK); circ(914, 442, 6, INK)
arc([866, 446, 918, 492], 15, 165, INK, 6)            # smile
circ(848, 468, 11, (240, 150, 130, 170)); circ(936, 468, 11, (240, 150, 130, 170))
poly([(828, 612), (956, 612), (938, 500), (846, 500)], TEAL, INK, 5)   # body
poly([(856, 612), (928, 612), (922, 522), (862, 522)], (250, 244, 228), INK, 4)  # apron
line([(852, 530), (800, 544), (766, 528)], TEAL, 34)  # sleeve
line([(800, 544), (766, 528)], SKIN2, 22)  # forearm
circ(762, 526, 15, SKIN2, INK, 4)
cup(752, 486, 66, 82, RED)
steam(734, 428, 96, 15, 9)
steam(766, 428, 118, 17, 9)
# counter
rrect([688, 584, 1030, 628], 10, (146, 96, 58), INK, 6)   # top slab
rect([706, 628, 1024, 902], TEAL_D, INK, 6)
for x in (760, 850, 940):
    rrect([x, 656, x + 64, 856], 10, None, (18, 74, 78), 6)
# pastry dome on the counter
arc([920, 492, 1010, 592], 180, 360, (140, 185, 205), 7)
line([(938, 512), (952, 500)], (255,255,255), 6)
ell([932, 556, 998, 590], (232, 164, 52), INK, 4)
circ(965, 540, 9, RED, INK, 3)
line([(916, 590), (1014, 590)], INK, 7)
# tip jar + stacked cups
rrect([796, 522, 838, 588], 8, (200, 230, 245, 130), INK, 4)
circ(812, 570, 10, GOLD, INK, 3); circ(826, 578, 9, GOLD, INK, 3)


# ------------------------------------------------------------------- humans
def human(cx, feet, hgt, coat, coat_d, hat, skin, pose):
    """Bundled-up customer in profile-ish 3/4, facing right (+x)."""
    head_r = hgt * 0.115
    head_cy = feet - hgt + head_r
    hip = feet - hgt * 0.34
    sh = head_cy + head_r * 1.55          # shoulder line
    w = hgt * 0.30
    # legs + boots
    for dx in (-w * 0.20, w * 0.16):
        rrect([cx + dx - 15, hip, cx + dx + 15, feet - 14], 12, (66, 58, 72), INK, 4)
        poly([(cx + dx - 16, feet), (cx + dx + 30, feet), (cx + dx + 30, feet - 18),
              (cx + dx - 16, feet - 18)], (52, 40, 34), INK, 4)
    # coat
    poly([(cx - w / 2, hip + 26), (cx + w / 2, hip + 26), (cx + w * 0.40, sh),
          (cx - w * 0.40, sh)], coat, INK, 6)
    line([(cx + w * 0.10, sh + 8), (cx + w * 0.16, hip + 20)], coat_d, 6)
    for i in range(3):
        circ(cx + w * 0.13, sh + 44 + i * 44, 6, INK)
    # far arm hanging
    line([(cx - w * 0.34, sh + 26), (cx - w * 0.46, hip - 30)], coat_d, 30)
    circ(cx - w * 0.46, hip - 22, 14, skin, INK, 4)
    # head, nose bump to the right, bored eye
    circ(cx, head_cy, head_r, skin, INK, 5)
    circ(cx + head_r * 0.92, head_cy + 6, head_r * 0.20, skin, INK, 4)
    circ(cx + head_r * 0.42, head_cy + head_r * 0.16, 7, INK)
    arc([cx + head_r * 0.24, head_cy - head_r * 0.02, cx + head_r * 0.62, head_cy + head_r * 0.22], 200, 330, INK, 5)
    arc([cx + head_r * 0.30, head_cy + head_r * 0.28, cx + head_r * 0.85, head_cy + head_r * 0.75],
        20, 120, INK, 5)
    circ(cx + head_r * 0.55, head_cy + head_r * 0.34, 10, (240, 150, 130, 150))
    # beanie + scarf
    arc([cx - head_r - 4, head_cy - head_r - 16, cx + head_r + 4, head_cy + head_r * 0.5],
        180, 360, hat, 30)
    rrect([cx - head_r - 6, head_cy - head_r * 0.42, cx + head_r + 6, head_cy - head_r * 0.10],
          12, hat, INK, 5)
    circ(cx, head_cy - head_r - 14, 15, SNOW, INK, 4)
    rrect([cx - head_r * 0.95, sh - 26, cx + head_r * 0.95, sh + 8], 14, hat, INK, 5)
    if pose == "phone":   # front of queue: scrolling, cup already in hand
        line([(cx + w * 0.30, sh + 30), (cx + w * 0.62, sh + 96)], coat, 30)
        circ(cx + w * 0.64, sh + 100, 14, skin, INK, 4)
        rrect([cx + w * 0.60, sh + 62, cx + w * 0.60 + 34, sh + 122], 7, (40, 44, 58), INK, 4)
        rrect([cx + w * 0.60 + 5, sh + 68, cx + w * 0.60 + 29, sh + 116], 4, (170, 215, 240))
    elif pose == "bag":   # middle: shopping bag, checking the time
        line([(cx + w * 0.30, sh + 30), (cx + w * 0.55, hip - 46)], coat, 30)
        circ(cx + w * 0.56, hip - 40, 14, skin, INK, 4)
        arc([cx + w * 0.56 - 22, hip - 58, cx + w * 0.56 + 22, hip - 6], 180, 360, INK, 5)
        poly([(cx + w * 0.56 - 34, hip - 18), (cx + w * 0.56 + 34, hip - 18),
              (cx + w * 0.56 + 28, hip + 62), (cx + w * 0.56 - 28, hip + 62)], (250, 244, 228), INK, 5)
        circ(cx + w * 0.56, hip + 22, 13, RED)


# wet footprints trailing in from the door (left) to the snowman
for i, (x, y) in enumerate([(28, 946), (86, 928), (140, 948)]):
    ell([x, y, x + 44, y + 15], (150, 196, 228, 190))

# queue, back to front: middle human, front human (snowman drawn last, hero)
human(492, 902, 452, MUSTARD, (196, 132, 34), TEAL, SKIN, "bag")
human(640, 892, 428, TEAL, TEAL_D, RED, SKIN2, "phone")

# ------------------------------------------------------------------ snowman
SX = 252
# melt puddle first (under him), with drips
ell([SX - 196, 884, SX + 210, 952], (150, 196, 228, 235))
ell([SX - 150, 896, SX + 150, 940], (178, 216, 242, 255))
for x, y, r in [(SX - 178, 930, 13), (SX + 186, 922, 11), (SX + 120, 944, 9)]:
    circ(x, y, r, (150, 196, 228))
# soft shadow
ell([SX - 150, 872, SX + 160, 916], (90, 55, 30, 70))

# twig arm behind body (left, holding his empty cup low)
line([(SX - 96, 688), (SX - 170, 726), (SX - 188, 772)], BROWN, 13)
line([(SX - 188, 772), (SX - 216, 748)], BROWN, 8)
line([(SX - 188, 772), (SX - 220, 780)], BROWN, 8)

# body: big base + belly shading
ell([SX - 152, 640, SX + 152, 916], SNOW, INK, 6)
ell([SX + 40, 700, SX + 152, 916], (SNOW_SHADE[0], SNOW_SHADE[1], SNOW_SHADE[2], 62))
ell([SX - 152, 640, SX + 152, 916], None, INK, 6)
# coal buttons
for y in (712, 772, 832):
    circ(SX + 6, y, 11, (48, 44, 52), INK, 3)

# head
HX, HY, HR = SX + 8, 512, 108
circ(HX, HY, HR, SNOW, INK, 6)
ell([HX + 34, HY + 6, HX + HR, HY + HR], (SNOW_SHADE[0], SNOW_SHADE[1], SNOW_SHADE[2], 52))
circ(HX, HY, HR, None, INK, 6)
# earmuffs
arc([HX - HR - 8, HY - HR - 14, HX + HR + 8, HY + 40], 195, 345, RED, 13)
circ(HX - HR + 4, HY - 6, 30, RED, INK, 5)
circ(HX - HR + 4, HY - 6, 17, (240, 120, 110))
# hopeful eyes, looking up-right toward the counter
for ex in (HX + 18, HX + 66):
    ell([ex - 15, HY - 34, ex + 15, HY + 4], SNOW, INK, 4)
    circ(ex + 6, HY - 20, 8, INK)
    circ(ex + 9, HY - 24, 3, SNOW)
arc([HX - 2, HY - 62, HX + 40, HY - 34], 200, 330, INK, 6)    # raised brows
arc([HX + 46, HY - 62, HX + 88, HY - 34], 200, 330, INK, 6)
# carrot nose, long and drooping toward the steam
poly([(HX + 34, HY + 0), (HX + 150, HY + 44), (HX + 158, HY + 68), (HX + 40, HY + 34)],
     (240, 128, 40), INK, 5)
line([(HX + 92, HY + 18), (HX + 96, HY + 40)], (196, 92, 26), 5)
line([(HX + 118, HY + 30), (HX + 122, HY + 54)], (196, 92, 26), 5)
# small patient smile + blush + a melt droplet sliding down
arc([HX + 2, HY + 30, HX + 74, HY + 86], 25, 130, INK, 7)
circ(HX - 44, HY + 40, 17, (248, 160, 150, 180))
poly([(HX - 72, HY - 58), (HX - 58, HY - 30), (HX - 86, HY - 30)], ICE, INK, 4)
circ(HX - 72, HY - 32, 13, ICE, INK, 4)

# scarf: wrap + striped tail down the belly
rrect([HX - 96, HY + HR - 34, HX + 104, HY + HR + 22], 26, RED, INK, 6)
for x in range(int(HX - 70), int(HX + 96), 34):
    line([(x, HY + HR - 30), (x - 10, HY + HR + 18)], RED_D, 9)
poly([(HX - 78, HY + HR + 10), (HX - 26, HY + HR + 16), (HX - 34, HY + HR + 150),
      (HX - 86, HY + HR + 138)], RED, INK, 6)
for i, yy in enumerate(range(int(HY + HR + 44), int(HY + HR + 140), 30)):
    line([(HX - 82 + i * 2, yy), (HX - 30, yy + 5)], (255, 240, 205), 9)
for x in range(int(HX - 84), int(HX - 34), 12):   # fringe
    line([(x, HY + HR + 140), (x, HY + HR + 162)], RED_D, 6)

# front twig arm reaching forward, coin ready between twig fingers
line([(SX + 100, 706), (SX + 150, 688), (SX + 158, 650)], BROWN, 13)
line([(SX + 158, 650), (SX + 180, 626)], BROWN, 8)
line([(SX + 158, 650), (SX + 190, 656)], BROWN, 8)
circ(SX + 164, 632, 27, GOLD, INK, 5)
circ(SX + 164, 632, 19, None, (196, 140, 30), 4)
text(SX + 164, 634, "$", 34, (150, 102, 18))
# empty cup waiting in the low twig hand
cup(SX - 178, 798, 58, 72, TEAL, lid=False)
ell([SX - 207, 754, SX - 149, 774], (120, 82, 54), INK, 5)  # empty inside, seen from above

img = img.resize((W, H), Image.LANCZOS)
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")
