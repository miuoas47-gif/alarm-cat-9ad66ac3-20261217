#!/usr/bin/env python3
"""Caption-free funny image: a hopeless alarm clock vs. a sleeping cat.

Drawn entirely programmatically with PIL. No text, letters or numbers
appear anywhere in the picture. Deterministic: identical bytes on
every run. Writes output/entry.png, honouring MAKEFUN_OUTPUT_DIR.
"""
import os

from PIL import Image, ImageDraw

SS = 2            # supersampling factor for smooth edges
W = H = 1024      # final size
OUTLINE = (74, 44, 32)


def main():
    img = Image.new("RGB", (W * SS, H * SS), (253, 232, 200))
    d = ImageDraw.Draw(img, "RGBA")

    def s(v):
        return v * SS

    def box(b):
        return [s(v) for v in b]

    def pts(p):
        return [(s(x), s(y)) for x, y in p]

    def ellipse(b, fill, outline=OUTLINE, width=6):
        d.ellipse(box(b), fill=fill,
                  outline=outline, width=s(width) if outline else 1)

    def line(p, fill=OUTLINE, width=7):
        d.line(pts(p), fill=fill, width=s(width), joint="curve")
        for x, y in (p[0], p[-1]):  # round caps
            r = width / 2
            d.ellipse(box([x - r, y - r, x + r, y + r]), fill=fill)

    def poly(p, fill, outline=OUTLINE, width=6):
        d.polygon(pts(p), fill=fill)
        if outline:
            d.line(pts(p + [p[0]]), fill=outline, width=s(width),
                   joint="curve")

    def arc(b, start, end, fill=OUTLINE, width=7):
        d.arc(box(b), start, end, fill=fill, width=s(width))

    def rrect(b, radius, fill, outline=OUTLINE, width=6):
        d.rounded_rectangle(box(b), radius=s(radius), fill=fill,
                            outline=outline,
                            width=s(width) if outline else 1)

    def drop(cx, cy, r, fill=(90, 180, 235)):
        """A teardrop (sweat / water)."""
        poly([(cx, cy - r * 1.7), (cx - r * 0.85, cy + r * 0.35),
              (cx + r * 0.85, cy + r * 0.35)], fill, outline=None)
        ellipse([cx - r, cy - r * 0.55, cx + r, cy + r * 1.25], fill,
                outline=None)

    # ---------- background: dawn wall + floor ----------
    top, bottom = (255, 238, 205), (255, 205, 155)
    for y in range(H * SS):
        t = y / (H * SS)
        if t < 0.74:
            c = tuple(int(top[i] + (bottom[i] - top[i]) * t / 0.74)
                      for i in range(3))
        else:
            c = (201, 138, 94)
        d.line([(0, y), (W * SS, y)], fill=c)
    line([(0, 758), (W, 758)], fill=(150, 96, 58), width=6)
    for x in range(-200, W + 200, 170):  # floorboards
        line([(x, 762), (x - 90, H)], fill=(178, 116, 72), width=5)

    # ---------- window with sunrise (top right) ----------
    rrect([648, 58, 958, 348], 26, (255, 183, 120), width=10)
    d.pieslice(box([716, 168, 890, 342]), 180, 360, fill=(255, 140, 66))
    ellipse([748, 196, 858, 306], (255, 205, 84), outline=None)
    poly([(648, 300), (760, 238), (850, 300), (958, 252), (958, 348),
          (648, 348)], (226, 128, 92), outline=None)
    line([(803, 58), (803, 348)], fill=OUTLINE, width=9)
    line([(648, 203), (958, 203)], fill=OUTLINE, width=9)
    rrect([648, 58, 958, 348], 26, None, width=10)
    poly([(648, 58), (716, 58), (688, 348), (648, 348)], (64, 160, 158))
    poly([(958, 58), (890, 58), (918, 348), (958, 348)], (64, 160, 158))

    # rug
    ellipse([70, 800, 980, 985], (84, 170, 166))
    ellipse([120, 825, 930, 962], (110, 192, 186), outline=None)

    # ---------- the impossibly sleepy orange cat ----------
    # bed
    ellipse([512, 648, 992, 912], (52, 128, 140))
    ellipse([548, 672, 956, 880], (84, 170, 176), outline=None)
    # tail curled around the front, striped
    arc([575, 640, 965, 905], 25, 168, fill=(245, 154, 60), width=52)
    arc([575, 640, 965, 905], 25, 168, fill=OUTLINE, width=4)
    for a in (52, 78, 104, 130):
        import math
        cx, cy, rx, ry = 770, 772, 195, 132
        x = cx + rx * math.cos(math.radians(a))
        y = cy + ry * math.sin(math.radians(a))
        line([(x - 16, y - 18), (x + 10, y + 20)], fill=(217, 111, 30),
             width=13)
    # body
    ellipse([612, 498, 972, 838], (245, 154, 60))
    ellipse([688, 628, 920, 828], (255, 224, 178), outline=None)  # belly
    for i, x in enumerate((872, 912, 944)):  # back stripes
        arc([x - 60, 520 + i * 34, x + 60, 660 + i * 34], 300, 60,
            fill=(217, 111, 30), width=15)
    # stretched front paw, utterly unbothered
    rrect([498, 712, 712, 782], 35, (245, 154, 60))
    for x in (540, 578):
        arc([x, 722, x + 34, 772], 270, 90, width=5)
    ellipse([806, 742, 946, 828], (245, 154, 60))  # hind paw
    for x in (884, 912):
        arc([x, 756, x + 30, 812], 270, 90, width=5)
    # ears
    poly([(648, 512), (632, 408), (726, 466)], (245, 154, 60))
    poly([(656, 488), (650, 436), (700, 468)], (255, 170, 170),
         outline=None)
    poly([(806, 470), (862, 388), (878, 500)], (245, 154, 60))
    poly([(822, 462), (852, 416), (858, 480)], (255, 170, 170),
         outline=None)
    # head, resting sideways
    ellipse([618, 448, 862, 692], (245, 154, 60))
    for x in (706, 740, 774):  # forehead stripes
        line([(x, 458), (x - 4, 496)], fill=(217, 111, 30), width=12)
    ellipse([652, 560, 828, 688], (255, 224, 178), outline=None)  # muzzle
    # serenely closed eyes
    arc([662, 522, 724, 574], 15, 165, width=9)
    arc([758, 522, 820, 574], 15, 165, width=9)
    # nose + tiny contented mouth
    poly([(724, 592), (758, 592), (741, 614)], (240, 110, 130))
    arc([706, 600, 742, 636], 10, 150, width=6)
    arc([740, 600, 776, 636], 30, 170, width=6)
    # whiskers
    for dy in (-16, 4, 24):
        line([(676, 600 + dy), (596, 592 + dy * 1.7)], width=4)
        line([(806, 600 + dy), (886, 592 + dy * 1.7)], width=4)
    # water droplets beading on the cat (the bucket already failed)
    drop(676, 486, 11)
    drop(830, 540, 9)
    drop(900, 640, 10)
    # sleep bubbles drifting up from the nose -- no letters, just bubbles
    for cx, cy, r in ((852, 452, 12), (888, 408, 18), (928, 352, 26)):
        ellipse([cx - r, cy - r, cx + r, cy + r], (255, 255, 255, 90),
                outline=(120, 170, 200), width=5)
        ellipse([cx - r * 0.45, cy - r * 0.55, cx - r * 0.05,
                 cy - r * 0.15], (255, 255, 255, 200), outline=None)

    # ---------- tipped-over bucket + puddle (foreground right) ----------
    ellipse([618, 884, 1006, 968], (140, 205, 240))       # puddle
    ellipse([690, 902, 930, 950], (180, 225, 250), outline=None)
    poly([(862, 788), (968, 806), (952, 916), (852, 900)],
         (140, 160, 180))                                  # bucket body
    line([(858, 826), (962, 844)], fill=(90, 115, 140), width=9)
    line([(854, 866), (956, 882)], fill=(90, 115, 140), width=9)
    ellipse([820, 782, 884, 906], (170, 190, 205))         # open rim
    ellipse([834, 800, 870, 888], (70, 95, 120), outline=None)
    arc([848, 726, 972, 852], 300, 140, fill=(90, 115, 140), width=8)
    for cx, cy in ((806, 906), (760, 930), (978, 946)):
        drop(cx, cy, 9)

    # ---------- the hopeless alarm clock ----------
    # legs + shoes (one foot stomping in frustration)
    line([(215, 600), (200, 782)], width=20)
    line([(345, 600), (398, 742)], width=20)
    ellipse([138, 776, 262, 828], (70, 70, 110))           # planted shoe
    ellipse([356, 716, 472, 766], (70, 70, 110))           # raised shoe
    # left arm holding a cymbal out wide
    line([(150, 470), (78, 528)], width=20)
    # right arm thrusting the megaphone at the cat
    line([(412, 452), (474, 502)], width=20)
    # bells on top, ringing hard
    line([(205, 322), (172, 262)], width=14)
    line([(355, 322), (388, 262)], width=14)
    ellipse([92, 196, 252, 292], (246, 196, 64))
    ellipse([308, 196, 468, 292], (246, 196, 64))
    ellipse([140, 218, 204, 252], (255, 228, 140), outline=None)
    ellipse([356, 218, 420, 252], (255, 228, 140), outline=None)
    line([(280, 300), (280, 252)], width=12)               # hammer stem
    ellipse([258, 224, 302, 268], (200, 60, 50))           # hammer
    for cx in (172, 388):  # ringing arcs
        for r in (104, 138):
            arc([cx - r, 244 - r, cx + r, 244 + r], 195, 345,
                fill=(230, 120, 60), width=8)
    # body + face
    ellipse([118, 298, 442, 622], (232, 74, 60))
    ellipse([150, 330, 410, 590], (255, 246, 224))
    # clock hands (no numbers, no tick marks -- nothing text-like)
    line([(280, 468), (280, 404)], width=13)
    line([(280, 468), (336, 494)], width=13)
    ellipse([264, 452, 296, 484], (232, 74, 60))
    # exhausted, furious face: eyes glaring at the cat
    ellipse([196, 378, 252, 434], (255, 255, 255))
    ellipse([308, 378, 364, 434], (255, 255, 255))
    ellipse([224, 394, 250, 420], OUTLINE, outline=None)
    ellipse([336, 394, 362, 420], OUTLINE, outline=None)
    line([(192, 364), (256, 388)], width=12)               # angry brows
    line([(368, 364), (304, 388)], width=12)
    ellipse([240, 512, 320, 576], (140, 50, 45))           # shouting mouth
    ellipse([258, 540, 302, 572], (240, 130, 140), outline=None)
    ellipse([176, 470, 222, 506], (255, 170, 150), outline=None)
    ellipse([338, 470, 384, 506], (255, 170, 150), outline=None)
    drop(128, 352, 13)                                     # sweat
    drop(438, 340, 11)
    drop(466, 420, 9)

    # cymbal in the left hand + its twin crashed on the floor
    ellipse([8, 478, 168, 556], (246, 196, 64))
    ellipse([58, 496, 118, 538], (255, 228, 140))
    ellipse([72, 508, 104, 528], (200, 150, 40), outline=None)
    for r in (96, 128):
        arc([88 - r, 517 - r, 88 + r, 517 + r], 110, 250,
            fill=(230, 120, 60), width=7)
    ellipse([452, 838, 596, 896], (246, 196, 64))
    ellipse([496, 850, 552, 884], (255, 228, 140))

    # megaphone aimed straight at the cat's ear
    poly([(462, 414), (560, 356), (560, 544), (462, 486)],
         (64, 160, 158))
    poly([(516, 382), (538, 368), (538, 532), (516, 518)],
         (44, 128, 128), outline=None)
    ellipse([532, 346, 592, 554], (232, 74, 60))
    ellipse([548, 372, 580, 528], (150, 45, 40), outline=None)
    line([(478, 486), (478, 534)], width=15)               # handle
    ellipse([452, 492, 504, 542], (255, 246, 224))         # gripping hand
    for r in (48, 80, 112):  # blast arcs toward the cat
        arc([574 - r, 450 - r, 574 + r, 450 + r], 312, 48,
            fill=(232, 74, 60), width=9)

    # drum at the clock's feet, sticks mid-bang
    poly([(196, 724), (392, 724), (392, 838), (196, 838)], (70, 110, 190))
    for i in range(4):
        x = 196 + i * 49
        poly([(x, 838), (x + 24, 768), (x + 49, 838)], (232, 74, 60),
             outline=None)
    ellipse([196, 694, 392, 754], (255, 246, 224))
    ellipse([228, 706, 360, 742], (240, 228, 200), outline=None)
    line([(222, 640), (292, 712)], fill=(170, 116, 66), width=11)
    line([(380, 628), (310, 712)], fill=(170, 116, 66), width=11)
    ellipse([206, 622, 240, 656], (200, 150, 90))
    ellipse([364, 610, 398, 644], (200, 150, 90))
    for cx in (292, 310):
        for r in (34, 58):
            arc([cx - r, 716 - r, cx + r, 716 + r], 200, 340,
                fill=(230, 120, 60), width=6)

    # feather tickling the cat's nose -- also failing
    import math
    # curved spine from quill (lower left) to tip at the nose
    spine = []
    for i in range(21):
        t = i / 20
        x = 512 + (700 - 512) * t
        y = 700 + (604 - 700) * t - 46 * math.sin(math.pi * t)
        spine.append((x, y))
    # leaf outline: offset the spine by a width that swells then tapers
    upper, lower = [], []
    for i, (x, y) in enumerate(spine):
        t = i / 20
        wdt = 34 * math.sin(math.pi * min(t * 1.15, 1.0)) ** 0.8
        upper.append((x - wdt * 0.45, y - wdt))
        lower.append((x + wdt * 0.45, y + wdt * 0.8))
    poly(upper + lower[::-1], (214, 232, 245))
    line(spine, fill=(140, 170, 195), width=5)
    for i in range(3, 19, 3):  # barbs
        x, y = spine[i]
        t = i / 20
        wdt = 34 * math.sin(math.pi * min(t * 1.15, 1.0)) ** 0.8
        line([(x, y), (x - wdt * 0.4 + 12, y - wdt * 0.92)],
             fill=(160, 195, 220), width=4)
        line([(x, y), (x + wdt * 0.4 + 12, y + wdt * 0.72)],
             fill=(160, 195, 220), width=4)
    line([(512, 700), (486, 722)], fill=(170, 116, 66), width=7)  # quill
    for i in range(3):  # tickle wiggle marks by the nose
        arc([712 + i * 4, 548 + i * 30, 756 + i * 4, 582 + i * 30],
            300, 60, fill=(120, 170, 200), width=6)

    img = img.resize((W, H), Image.LANCZOS)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.png")
        img.save(path, format="PNG", optimize=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        img.save(os.path.join(out_dir, "entry.png"),
                 format="PNG", optimize=True)


if __name__ == "__main__":
    main()
