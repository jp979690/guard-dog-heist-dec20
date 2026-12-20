#!/usr/bin/env python3
"""Wordless comedy: the world's worst guard dog helps a raccoon
raid the snack counter instead of guarding the house.

Drawn with Pillow only: a moonlit kitchen, a proud golden dog
standing on its hind legs boosting a delighted raccoon onto the
counter, cookie jars tipping, snacks spilling, a guard cap
forgotten on the floor. No text anywhere in the picture.
"""
import math
import os

from PIL import Image, ImageDraw

W, H = 1280, 960
img = Image.new("RGB", (W, H), (38, 44, 74))
d = ImageDraw.Draw(img, "RGBA")

# --- kitchen backdrop: wall, window with moon, floor ---
for y in range(0, 660):
    t = y / 660
    d.line([(0, y), (W, y)], fill=(int(44 + 26 * t), int(52 + 24 * t), int(88 + 30 * t)))
d.rectangle([0, 660, W, H], fill=(96, 66, 44))
for x in range(-200, W, 160):
    d.line([(x, 660), (x + 90, H)], fill=(80, 54, 36), width=5)
d.line([(0, 660), (W, 660)], fill=(70, 46, 30), width=6)
# window
d.rounded_rectangle([880, 70, 1210, 400], 18, fill=(16, 22, 52), outline=(150, 110, 70), width=12)
d.line([(1045, 70), (1045, 400)], fill=(150, 110, 70), width=8)
d.line([(880, 235), (1210, 235)], fill=(150, 110, 70), width=8)
d.ellipse([1090, 105, 1175, 190], fill=(245, 238, 200))
d.ellipse([1062, 92, 1140, 175], fill=(16, 22, 52))
for sx, sy in [(920, 120), (990, 300), (930, 340), (1140, 320), (1010, 150)]:
    d.ellipse([sx, sy, sx + 7, sy + 7], fill=(255, 255, 230))
# hanging lamp, warm pool of light
d.line([(330, 0), (330, 90)], fill=(30, 30, 36), width=6)
d.polygon([(255, 165), (405, 165), (360, 88), (300, 88)], fill=(214, 84, 60))
d.ellipse([300, 150, 360, 190], fill=(255, 214, 120))
d.polygon([(255, 170), (405, 170), (640, 700), (40, 700)], fill=(255, 205, 110, 34))

# --- counter with cabinets ---
d.rectangle([470, 470, 1280, 520], fill=(176, 124, 78))
d.rectangle([470, 470, 1280, 492], fill=(205, 155, 102))
d.rectangle([500, 520, 1280, 900], fill=(84, 116, 120))
for x in (660, 850, 1040):
    d.line([(x, 520), (x, 900)], fill=(64, 92, 96), width=6)
    d.ellipse([x - 42, 660, x - 22, 680], fill=(230, 200, 130))
d.rectangle([470, 880, 1280, 905], fill=(60, 84, 88))

# snack jars and boxes on the counter (no labels, just shapes)
def jar(cx, base, r, body, lid, dots):
    d.rounded_rectangle([cx - r, base - r * 2.5, cx + r, base], 16,
                        fill=body, outline=(240, 240, 235, 160), width=4)
    d.rounded_rectangle([cx - r - 4, base - r * 2.5 - 22, cx + r + 4, base - r * 2.5 + 4],
                        8, fill=lid)
    for dx, dy in dots:
        d.ellipse([cx + dx - 13, base + dy - 13, cx + dx + 13, base + dy + 13],
                  fill=(120, 72, 34))
        for px, py in [(-5, -4), (4, 2), (0, 6)]:
            d.ellipse([cx + dx + px - 2, base + dy + py - 2,
                       cx + dx + px + 2, base + dy + py + 2], fill=(70, 40, 18))

jar(1160, 472, 62, (235, 205, 160, 210), (196, 60, 52),
    [(-26, -46), (22, -60), (-4, -104), (28, -128), (-30, -126)])
jar(1015, 472, 46, (250, 225, 170, 200), (60, 130, 170),
    [(-16, -38), (16, -70), (-8, -96)])
# tipped jar spilling cookies toward the raccoon
d.rounded_rectangle([735, 408, 855, 472], 16, fill=(235, 205, 160, 210),
                    outline=(240, 240, 235, 160), width=4)
d.ellipse([845, 402, 885, 478], fill=(196, 60, 52))

def cookie(cx, cy, r=22):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(198, 138, 78),
              outline=(150, 96, 48), width=3)
    for px, py in [(-8, -6), (7, -2), (-2, 8), (9, 9)]:
        d.ellipse([cx + px - 3, cy + py - 3, cx + px + 3, cy + py + 3],
                  fill=(84, 48, 22))

for cx, cy in [(905, 452), (940, 466), (700, 458), (665, 468)]:
    cookie(cx, cy)
# falling cookies, mid-air arc
for cx, cy, r in [(640, 560, 20), (600, 640, 22), (565, 730, 24), (700, 620, 18)]:
    cookie(cx, cy, r)
# cheese wedge and sausages on a plate
d.ellipse([520, 440, 660, 478], fill=(235, 235, 228))
d.polygon([(545, 462), (635, 462), (635, 412)], fill=(250, 196, 64))
for hx, hy in [(600, 448), (618, 432), (578, 454)]:
    d.ellipse([hx - 8, hy - 6, hx + 8, hy + 6], fill=(226, 164, 40))

# --- the guard dog: big, golden, standing, boosting the raccoon ---
fur, fur_dark, cream = (232, 172, 92), (196, 132, 62), (250, 228, 190)
# tail wagging hard, motion arcs
for i, ang in enumerate((-0.5, -0.15, 0.2)):
    tx = 235 + int(120 * math.cos(ang + 2.6))
    ty = 700 + int(120 * math.sin(ang + 2.6))
    d.line([(255, 730), (tx, ty)], fill=fur_dark, width=26 - i * 5)
    d.ellipse([tx - 16, ty - 16, tx + 16, ty + 16], fill=fur)
# hind legs and feet
d.rounded_rectangle([300, 720, 375, 905], 34, fill=fur)
d.rounded_rectangle([420, 720, 495, 905], 34, fill=fur_dark)
d.ellipse([282, 878, 392, 922], fill=cream)
d.ellipse([408, 878, 518, 922], fill=cream)
# body, proud chest
d.ellipse([255, 470, 560, 800], fill=fur)
d.ellipse([330, 540, 530, 790], fill=cream)
# front paws up under the raccoon, boosting
d.line([(480, 580), (640, 520)], fill=fur, width=52)
d.line([(455, 640), (620, 575)], fill=fur_dark, width=48)
d.ellipse([612, 488, 682, 548], fill=cream)
d.ellipse([592, 545, 662, 605], fill=cream)
# head: dopey pride, tongue out, eyes squeezed happy
d.ellipse([300, 250, 560, 510], fill=fur)
d.ellipse([268, 300, 348, 500], fill=fur_dark)          # floppy ear
d.ellipse([512, 300, 592, 500], fill=fur_dark)
d.ellipse([360, 380, 545, 505], fill=cream)              # muzzle
d.ellipse([468, 392, 532, 442], fill=(52, 38, 38))       # nose
d.arc([405, 408, 505, 490], 15, 150, fill=(90, 55, 40), width=7)
d.rounded_rectangle([438, 462, 492, 545], 24, fill=(244, 120, 140))  # tongue
d.line([(465, 480), (465, 530)], fill=(214, 92, 112), width=5)
for ex in (368, 462):                                    # happy closed eyes
    d.arc([ex, 330, ex + 58, 382], 200, 340, fill=(60, 40, 28), width=9)
d.ellipse([330, 415, 385, 455], fill=(244, 150, 130, 130))  # blush
# collar with a shiny tag (no lettering)
d.arc([318, 440, 548, 560], 20, 160, fill=(196, 60, 52), width=22)
d.ellipse([428, 522, 466, 560], fill=(250, 205, 80), outline=(200, 155, 40), width=3)

# --- the raccoon: tiny, thrilled, hugging a cookie jar ---
grey, grey_dark = (150, 152, 160), (92, 94, 104)
rx, ry = 700, 400
d.line([(rx - 60, ry + 90), (rx - 150, ry + 150)], fill=grey, width=34)  # striped tail
for i in range(3):
    tx, ty = rx - 92 - i * 26, ry + 112 + i * 15
    d.line([(tx, ty - 16), (tx - 12, ty + 16)], fill=grey_dark, width=13)
d.ellipse([rx - 78, ry - 20, rx + 78, ry + 150], fill=grey)              # body
d.ellipse([rx - 48, ry + 42, rx + 48, ry + 142], fill=(215, 216, 222))   # belly
d.polygon([(rx - 66, ry - 88), (rx - 30, ry - 128), (rx - 8, ry - 80)], fill=grey_dark)
d.polygon([(rx + 66, ry - 88), (rx + 30, ry - 128), (rx + 8, ry - 80)], fill=grey_dark)
d.ellipse([rx - 72, ry - 105, rx + 72, ry + 38], fill=grey)              # head
d.ellipse([rx - 70, ry - 62, rx + 70, ry + 6], fill=grey_dark)           # mask
for ex in (rx - 38, rx + 16):                                            # gleeful eyes
    d.ellipse([ex, ry - 52, ex + 24, ry - 26], fill=(255, 255, 255))
    d.ellipse([ex + 7, ry - 45, ex + 19, ry - 31], fill=(30, 28, 34))
d.ellipse([rx - 34, ry - 14, rx + 34, ry + 36], fill=(228, 228, 234))    # muzzle
d.ellipse([rx - 11, ry - 8, rx + 11, ry + 10], fill=(40, 36, 40))
d.arc([rx - 26, ry - 2, rx + 26, ry + 38], 15, 165, fill=(70, 60, 64), width=5)
# arms hugging the prize jar, feet kicking with joy
jar(rx + 108, ry + 128, 42, (235, 205, 160, 225), (60, 160, 110),
    [(-14, -34), (14, -58), (-6, -84)])
d.line([(rx + 55, ry + 55), (rx + 82, ry + 92)], fill=grey_dark, width=26)
d.line([(rx - 60, ry + 60), (rx - 105, ry + 18)], fill=grey_dark, width=24)  # thumbs-up-ish paw
d.ellipse([rx - 128, ry - 8, rx - 92, ry + 30], fill=grey_dark)
d.ellipse([rx - 70, ry + 132, rx - 6, ry + 166], fill=grey_dark)
d.ellipse([rx + 22, ry + 140, rx + 88, ry + 172], fill=grey_dark)
cookie(rx - 118, ry - 42, 20)  # cookie held high

# sparkles of triumph
for sx, sy, r in [(620, 250, 20), (830, 300, 15), (560, 350, 13), (880, 180, 16)]:
    d.polygon([(sx, sy - r), (sx + r // 3, sy - r // 3), (sx + r, sy),
               (sx + r // 3, sy + r // 3), (sx, sy + r), (sx - r // 3, sy + r // 3),
               (sx - r, sy), (sx - r // 3, sy - r // 3)], fill=(255, 224, 110))

# forgotten guard cap on the floor + crumb trail
d.ellipse([120, 872, 300, 922], fill=(52, 64, 110))
d.pieslice([140, 818, 282, 918], 180, 360, fill=(66, 82, 140))
d.ellipse([196, 838, 228, 866], fill=(250, 205, 80))
for cx, cy in [(360, 930), (470, 945), (590, 928), (720, 948)]:
    cookie(cx, cy, 13)

# Revision pass, 20 December: the crumb trail and the forgotten
# guard cap stay in frame, because the joke needs evidence. The
# dog is not failing at the job; the dog has switched sides and
# is proud of the new team, which is funnier than mere clumsiness.
# Second look, same morning: the moonlit window and the warm lamp
# keep the kitchen readable at a glance, so the two faces carry
# the story before any detail does. Dopey pride on the left,
# masked delight on the right, snacks everywhere in between.
os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
print("wrote /output/entry.png", img.size)
