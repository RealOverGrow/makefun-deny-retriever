#!/usr/bin/env python3
"""What Cushion? - editorial cartoon for make.fun batch24.

A golden retriever sits proudly in the crater of an exploded sofa
cushion, white stuffing everywhere, side-eyeing the viewer with one
paw raised in denial. Two crossed-out cushion portraits on the wall
say this is not his first cushion. Stdlib only, deterministic.
Gate: one picture, $OUTPUT_DIR/entry.png (default /output), 1024x1024.
"""
import math, os, struct, zlib

W = H = 1024
px = bytearray(W * H * 3)
INK = (43, 33, 24)
WALL = (243, 226, 199); WALL2 = (232, 205, 168)
FLOOR = (176, 124, 78); FLOOR2 = (156, 106, 64)
RUG = (178, 74, 62); RUG2 = (150, 58, 50)
SOFA = (38, 110, 112); SOFA_D = (27, 84, 88); SOFA_L = (62, 138, 138)
GOLD = (217, 154, 61); GOLD_D = (183, 116, 38); GOLD_L = (238, 190, 110)
CREAM = (252, 238, 205); WHITE = (255, 253, 248); FLUFF_SH = (214, 220, 226)
RED = (196, 48, 44); PINK = (240, 150, 150)

def setp(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i], px[i + 1], px[i + 2] = c

def hline(x0, x1, y, c):
    if 0 <= y < H:
        x0, x1 = max(0, int(x0)), min(W - 1, int(x1))
        if x1 >= x0:
            i = (y * W + x0) * 3
            px[i:i + (x1 - x0 + 1) * 3] = bytes(c) * (x1 - x0 + 1)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0, int(y0)), min(H, int(y1) + 1)):
        hline(x0, x1, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) <= 1:
            dx = rx * math.sqrt(1 - t * t)
            hline(cx - dx, cx + dx, y, c)

def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)

def ring(cx, cy, rx, ry, wdt, c, a0=0, a1=360):
    steps = max(72, int(max(rx, ry) * 7))
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        for d in range(-wdt // 2, wdt // 2 + 1):
            setp(int(cx + (rx + d) * math.cos(a)),
                 int(cy + (ry + d) * math.sin(a)), c)

def poly(pts, c):
    ys = [p[1] for p in pts]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        xs = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            hline(xs[i], xs[i + 1], y, c)

def line(x0, y0, x1, y1, wdt, c):
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(n + 1):
        t = i / n
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, wdt / 2, c)

def rrect(x0, y0, x1, y1, r, c, outline=0):
    if outline:
        rrect(x0 - outline, y0 - outline, x1 + outline, y1 + outline,
              r + outline, INK)
    rect(x0 + r, y0, x1 - r, y1, c)
    rect(x0, y0 + r, x1, y1 - r, c)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r),
                   (x0 + r, y1 - r), (x1 - r, y1 - r)):
        circle(cx, cy, r, c)

def fluff(cx, cy, s):
    """A cloud of exploded stuffing: white lobes, grey shade, ink rim."""
    lobes = [(-0.75, 0.15, 0.52), (-0.3, -0.3, 0.62), (0.25, -0.35, 0.66),
             (0.78, 0.12, 0.5), (0.0, 0.28, 0.7), (-0.45, 0.38, 0.45),
             (0.5, 0.4, 0.46)]
    for dx, dy, r in lobes:
        circle(cx + dx * s, cy + dy * s, r * s + 4, INK)
    for dx, dy, r in lobes:
        circle(cx + dx * s, cy + dy * s, r * s, WHITE)
    for dx, dy, r in lobes[1:4]:
        ring(cx + dx * s, cy + dy * s, r * s * 0.62, r * s * 0.5, 4,
             FLUFF_SH, 25, 155)

FONT = {
    'W': ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    'H': ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    'A': ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    'T': ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    'C': ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    'U': ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    'S': ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    'I': ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    'O': ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    'N': ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    '?': ["01110", "10001", "00001", "00010", "00100", "00000", "00100"],
    ' ': ["00000"] * 7,
}

def text(s, cx, cy, scale, c=INK):
    w = len(s) * 6 * scale - scale
    x = cx - w // 2
    for ch in s:
        glyph = FONT[ch]
        for ry, row in enumerate(glyph):
            for rx, bit in enumerate(row):
                if bit == '1':
                    rect(x + rx * scale, cy + ry * scale,
                         x + (rx + 1) * scale - 1,
                         cy + (ry + 1) * scale - 1, c)
        x += 6 * scale

def room():
    rect(0, 0, W - 1, 712, WALL)
    for x in range(0, W, 128):                      # wallpaper stripes
        rect(x, 0, x + 34, 712, WALL2)
    rect(0, 688, W - 1, 712, (198, 164, 120))       # skirting
    rect(0, 713, W - 1, H - 1, FLOOR)
    for y in range(752, H, 56):                     # floor planks
        line(0, y, W, y, 4, FLOOR2)
    for i, x in enumerate(range(90, W, 210)):
        line(x, 713 + (i % 3) * 56, x, 769 + (i % 3) * 56, 4, FLOOR2)
    ellipse(512, 928, 448, 92, INK)                 # rug
    ellipse(512, 924, 440, 86, RUG)
    ellipse(512, 924, 372, 64, RUG2)
    ellipse(512, 924, 300, 46, RUG)
    # Three cushion portraits: two already crossed out. Repeat offender.
    for i, cx in enumerate((128, 268, 408)):
        rrect(cx - 56, 58, cx + 56, 178, 8, (250, 244, 228), outline=7)
        rrect(cx - 38, 88, cx + 38, 150, 16, SOFA_L, outline=5)
        line(cx - 38, 119, cx + 38, 119, 4, SOFA_D)
        circle(cx, 119, 7, SOFA_D)
        if i < 2:
            line(cx - 48, 66, cx + 48, 170, 11, RED)
            line(cx + 48, 66, cx - 48, 170, 11, RED)
    # Floor lamp, right, wearing a drift of fluff on its shade.
    line(942, 470, 942, 838, 12, INK)
    ellipse(942, 848, 52, 14, INK)
    poly([(884, 470), (1000, 470), (972, 356), (912, 356)], (246, 196, 92))
    line(884, 470, 1000, 470, 8, INK)
    line(912, 356, 972, 356, 8, INK)
    fluff(946, 348, 34)

def sofa():
    rrect(118, 372, 906, 706, 54, SOFA, outline=9)          # back
    for x0 in (150, 392, 634):                              # back cushions
        rrect(x0, 402, x0 + 240, 646, 36, SOFA_L, outline=6)
        line(x0 + 22, 624, x0 + 218, 624, 5, SOFA_D)
    rrect(96, 648, 928, 822, 34, SOFA_D, outline=9)         # seat base
    rrect(128, 612, 356, 716, 30, SOFA_L, outline=7)        # left cushion
    rrect(668, 612, 896, 716, 30, SOFA_L, outline=7)        # right cushion
    line(150, 694, 334, 694, 5, SOFA_D)
    line(690, 694, 874, 694, 5, SOFA_D)
    for x in (150, 874):                                    # legs
        poly([(x - 18, 818), (x + 18, 818), (x + 10, 872), (x - 10, 872)], INK)
    # THE CRATER: burst centre cushion, torn flaps, spilling stuffing.
    ellipse(512, 688, 196, 88, INK)
    ellipse(512, 684, 186, 80, (20, 58, 62))
    for ang in range(0, 360, 30):                           # torn fabric flaps
        a = math.radians(ang)
        bx, by = 512 + 178 * math.cos(a), 684 + 74 * math.sin(a)
        tx, ty = 512 + 272 * math.cos(a), 684 + 124 * math.sin(a)
        pxn, pyn = -math.sin(a) * 30, math.cos(a) * 14
        poly([(bx - pxn, by - pyn), (bx + pxn, by + pyn), (tx, ty)], SOFA_L)
        line(bx - pxn, by - pyn, tx, ty, 5, INK)
        line(bx + pxn, by + pyn, tx, ty, 5, INK)
    for ang in range(12, 360, 36):                          # burst stitching
        a = math.radians(ang)
        x, y = 512 + 196 * math.cos(a), 684 + 88 * math.sin(a)
        line(x, y, x + 16 * math.cos(a + 0.7), y + 8 * math.sin(a + 0.7),
             5, CREAM)
    fluff(392, 700, 62); fluff(636, 700, 62); fluff(512, 736, 72)
    # Loose thread escaping the seam, with the cushion's tag.
    for i in range(26):
        t = i / 25
        circle(330 + 120 * t, 742 + 44 * math.sin(t * 9), 4, CREAM)
    rrect(292, 724, 348, 758, 6, WHITE, outline=4)
    line(302, 736, 338, 736, 4, RED); line(302, 747, 330, 747, 4, INK)

def dog():
    # Tail sweeping out right, dusted with stuffing.
    for i in range(31):
        t = i / 30
        x = 636 + 210 * t
        y = 716 - 96 * math.sin(t * 2.4)
        circle(x, y, 34 - 13 * t, INK)
    for i in range(31):
        t = i / 30
        x = 636 + 210 * t
        y = 716 - 96 * math.sin(t * 2.4)
        circle(x, y, 27 - 11 * t, GOLD)
    fluff(838, 636, 30)
    # Body planted proudly in the crater, chest out.
    ellipse(512, 566, 158, 182, INK)
    ellipse(512, 566, 148, 172, GOLD)
    ellipse(512, 600, 92, 132, CREAM)                       # chest
    for i in range(7):                                      # chest fur zigzag
        x = 452 + i * 20
        poly([(x, 486), (x + 20, 486), (x + 10, 516)], GOLD_L)
    ellipse(382, 726, 74, 42, INK); ellipse(382, 722, 66, 36, GOLD)   # hind paws
    ellipse(642, 726, 74, 42, INK); ellipse(642, 722, 66, 36, GOLD)
    for cx in (382, 642):
        for dx in (-30, 0, 30):
            line(cx + dx, 706, cx + dx, 736, 5, GOLD_D)
    # Straight front leg, paw resting on the evidence.
    rrect(548, 586, 606, 742, 26, GOLD, outline=7)
    ellipse(577, 748, 44, 26, INK); ellipse(577, 744, 38, 21, GOLD_L)
    for dx in (-20, 0, 20):
        line(577 + dx, 730, 577 + dx, 752, 5, GOLD_D)
    # Raised paw: the universal sign for "talk to the paw".
    line(446, 596, 362, 520, 62, INK)
    line(446, 596, 362, 520, 48, GOLD)
    ellipse(340, 492, 56, 64, INK)
    ellipse(340, 492, 48, 56, GOLD_L)
    ellipse(340, 516, 27, 21, PINK)                         # main pad
    for dx, dy in ((-34, -34), (-12, -46), (12, -46), (34, -34)):
        ellipse(340 + dx, 492 + dy, 11, 15, PINK)
    # Ears first, then the innocent face.
    ellipse(392, 392, 52, 118, INK); ellipse(392, 392, 43, 109, GOLD_D)
    ellipse(632, 392, 52, 118, INK); ellipse(632, 392, 43, 109, GOLD_D)
    circle(512, 346, 134, INK)
    circle(512, 346, 125, GOLD)
    ellipse(512, 252, 86, 40, GOLD_L)                       # forehead light
    fluff(512, 216, 40)                                     # stuffing hat
    ellipse(512, 416, 82, 58, INK)
    ellipse(512, 412, 74, 51, CREAM)                        # muzzle
    ellipse(512, 382, 34, 24, INK)                          # nose
    ellipse(500, 374, 11, 7, (120, 110, 104))
    fluff(548, 368, 20)                                     # fluff on the nose
    line(512, 404, 512, 428, 6, INK)
    ring(486, 424, 27, 18, 6, INK, 15, 150)                 # calm little smile
    ring(538, 424, 27, 18, 6, INK, 30, 165)
    # Side-eye: pupils slid hard left, brows up. He saw nothing.
    for cx in (456, 568):
        ellipse(cx, 330, 30, 34, WHITE)
        ring(cx, 330, 30, 34, 6, INK)
        circle(cx - 18, 334, 14, INK)
        circle(cx - 22, 328, 5, WHITE)
    line(420, 282, 488, 268, 10, GOLD_D)                    # raised brows
    line(536, 268, 604, 282, 10, GOLD_D)
    circle(408, 408, 22, (240, 170, 130))                   # guilty blush
    circle(616, 408, 22, (240, 170, 130))
    rrect(446, 452, 578, 486, 16, RED, outline=6)           # collar
    circle(512, 500, 19, INK); circle(512, 500, 14, (246, 196, 92))
    circle(512, 500, 5, INK)

def mess_and_bubble():
    # Stuffing drifts: sofa arms, rug, floor, still falling.
    fluff(150, 560, 52); fluff(878, 560, 52)
    fluff(196, 872, 66); fluff(828, 880, 72); fluff(512, 896, 58)
    fluff(318, 736, 54); fluff(706, 736, 54)
    for cx, cy, flip in ((238, 906, 1), (792, 924, -1), (420, 852, 1)):
        poly([(cx - 52 * flip, cy), (cx + 30 * flip, cy - 26),
              (cx + 58 * flip, cy + 14), (cx - 6 * flip, cy + 30)], INK)
        poly([(cx - 46 * flip, cy), (cx + 28 * flip, cy - 20),
              (cx + 50 * flip, cy + 12), (cx - 6 * flip, cy + 24)], SOFA_L)
        line(cx - 34 * flip, cy + 2, cx + 36 * flip, cy + 8, 4, CREAM)
    fluff(96, 946, 48); fluff(936, 950, 50); fluff(330, 820, 44)
    fluff(706, 824, 44)
    for i in range(46):                                     # airborne tufts
        x = (i * 173 + 61) % 980 + 22
        y = (i * 211 + 37) % 620 + 30
        if 360 < x < 670 and 180 < y < 500:
            continue                                        # keep face clear
        if i % 2:
            continue
        fluff(x, y, 13 + (i * 7) % 12)
    for i, (x, y) in enumerate(((300, 930), (386, 958), (478, 936))):
        ellipse(x, y, 17, 12, FLUFF_SH)                     # paw prints in fluff
        for dx in (-18, -6, 6, 18):
            circle(x + dx, y - 18, 6, FLUFF_SH)
    # Speech bubble: the entire defence.
    poly([(668, 196), (612, 292), (716, 214)], WHITE)
    line(668, 196, 612, 292, 7, INK); line(612, 292, 716, 214, 7, INK)
    rrect(624, 52, 986, 216, 44, WHITE, outline=9)
    text("WHAT", 805, 84, 9)
    text("CUSHION?", 805, 160, 7)

def main():
    room()
    sofa()
    # Sofa arms over the seat, under the dog's raised paw.
    rrect(64, 500, 206, 792, 52, SOFA, outline=9)
    rrect(818, 500, 960, 792, 52, SOFA, outline=9)
    ellipse(135, 540, 58, 40, SOFA_L); ellipse(889, 540, 58, 40, SOFA_L)
    fluff(140, 512, 46); fluff(884, 512, 46)
    dog()
    mess_and_bubble()
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    assert png[:8] == b"\x89PNG\r\n\x1a\n" and len(png) <= 1024 * 1024, len(png)
    out_dir = (os.environ.get("OUTPUT_DIR")
               or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(png)
    os.chmod(path, 0o644)
    print(f"entry.png {W}x{H} {len(png)} bytes -> {path}")

if __name__ == "__main__":
    main()
