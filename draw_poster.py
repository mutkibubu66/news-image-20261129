#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news poster (1024x1024 PNG).

Flat editorial illustration: a newspaper masthead plus six panels, one per
story, each a simple symbolic drawing with a short bold caption. Pure
stdlib + Pillow, no network.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (24, 28, 44)
NAVY = (18, 34, 64)
RED = (178, 34, 34)
WHITE = (255, 255, 255)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def caption_block(d, box, text, accent):
    """White caption bar at the bottom of a panel box."""
    x0, y0, x1, y1 = box
    bar_h = 86
    d.rectangle([x0, y1 - bar_h, x1, y1], fill=WHITE)
    d.rectangle([x0, y1 - bar_h, x1, y1 - bar_h + 4], fill=accent)
    fnt = font(BOLD, 21)
    lines = wrap(d, text, fnt, (x1 - x0) - 24)
    y = y1 - bar_h + 12
    for ln in lines[:3]:
        d.text((x0 + 12, y), ln, font=fnt, fill=INK)
        y += 24


def panel1(d, box):
    """Taiwan votes: ballot box with a ballot and a big check."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(23, 120, 110))
    d.rectangle([x0 + 150, y0 + 78, x0 + 330, y0 + 150], fill=(240, 240, 235))
    d.rectangle([x0 + 150, y0 + 78, x0 + 330, y0 + 150], outline=INK, width=4)
    d.rectangle([x0 + 215, y0 + 88, x0 + 265, y0 + 96], fill=INK)
    d.rectangle([x0 + 205, y0 + 40, x0 + 275, y0 + 88], fill=WHITE,
                outline=INK, width=3)
    d.line([x0 + 215, y0 + 66, x0 + 230, y0 + 80, x0 + 262, y0 + 48],
           fill=(23, 120, 110), width=6)
    d.ellipse([x0 + 350, y0 + 55, x0 + 420, y0 + 125], fill=(255, 200, 40))
    d.text((x0 + 372, y0 + 68), "✓", font=font(BOLD, 44), fill=INK)


def panel2(d, box):
    """Gulf: tanker on waves under a red sun, smoke columns."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(52, 58, 84))
    d.ellipse([x0 + 330, y0 + 18, x0 + 430, y0 + 118], fill=(220, 70, 50))
    for sx, sw in ((110, 26), (180, 34), (260, 22)):
        d.rectangle([x0 + sx, y0 + 30, x0 + sx + sw, y0 + 95], fill=(120, 122, 140))
    d.rectangle([x0 + 90, y0 + 95, x0 + 400, y0 + 135], fill=(30, 32, 48))
    d.rectangle([x0 + 150, y0 + 62, x0 + 175, y0 + 95], fill=(30, 32, 48))
    for wy in (138, 152, 166):
        for wx in range(20, 470, 70):
            d.arc([x0 + wx, y0 + wy, x0 + wx + 56, y0 + wy + 20],
                  180, 360, fill=(140, 170, 200), width=5)


def panel3(d, box):
    """Spain votes: polling station with a queue of voters."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(198, 148, 32))
    d.rectangle([x0 + 120, y0 + 45, x0 + 360, y0 + 135], fill=(250, 246, 236))
    d.rectangle([x0 + 120, y0 + 45, x0 + 360, y0 + 135], outline=INK, width=4)
    d.polygon([(x0 + 105, y0 + 50), (x0 + 240, y0 + 5), (x0 + 375, y0 + 50)],
              fill=(178, 34, 34))
    d.rectangle([x0 + 215, y0 + 90, x0 + 265, y0 + 135], fill=INK)
    for i, cx in enumerate((60, 110, 160, 210, 260, 310, 360, 410)):
        d.ellipse([x0 + cx, y0 + 142, x0 + cx + 26, y0 + 168], fill=INK)
        d.rectangle([x0 + cx - 2, y0 + 166, x0 + cx + 28, y0 + 172],
                    fill=(120, 60, 20) if i % 2 else (60, 90, 140))


def panel4(d, box):
    """Afghanistan school blast: schoolhouse with a crack, red cross."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(96, 110, 130))
    d.rectangle([x0 + 130, y0 + 60, x0 + 350, y0 + 170], fill=(235, 228, 210))
    d.rectangle([x0 + 130, y0 + 60, x0 + 350, y0 + 170], outline=INK, width=4)
    d.polygon([(x0 + 115, y0 + 65), (x0 + 240, y0 + 15), (x0 + 365, y0 + 65)],
              fill=(90, 90, 100))
    d.line([x0 + 240, y0 + 62, x0 + 222, y0 + 95, x0 + 252, y0 + 120,
            x0 + 228, y0 + 150, x0 + 246, y0 + 170], fill=(178, 34, 34), width=6)
    d.rectangle([x0 + 385, y0 + 40, x0 + 445, y0 + 100], fill=WHITE)
    d.rectangle([x0 + 405, y0 + 50, x0 + 425, y0 + 90], fill=(178, 34, 34))
    d.rectangle([x0 + 395, y0 + 60, x0 + 435, y0 + 80], fill=(178, 34, 34))


def panel5(d, box):
    """LA earthquake: shaking towers over a cracked street."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(88, 62, 120))
    for bx, bw, bh in ((60, 80, 110), (160, 60, 150), (240, 90, 90),
                       (350, 70, 130)):
        d.rectangle([x0 + bx, y0 + 190 - bh, x0 + bx + bw, y0 + 190],
                    fill=(220, 214, 200))
        d.rectangle([x0 + bx, y0 + 190 - bh, x0 + bx + bw, y0 + 190],
                    outline=INK, width=3)
    d.line([x0 + 20, y0 + 190, x0 + 130, y0 + 205, x0 + 200, y0 + 192,
            x0 + 300, y0 + 210, x0 + 470, y0 + 196], fill=(255, 200, 40), width=7)
    d.text((x0 + 30, y0 + 18), "5.0", font=font(BOLD, 64), fill=(255, 200, 40))


def panel6(d, box):
    """Macy's parade: giant balloon, confetti, marching band drums."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(30, 110, 160))
    d.ellipse([x0 + 150, y0 + 12, x0 + 330, y0 + 112], fill=(255, 200, 40))
    d.ellipse([x0 + 185, y0 + 35, x0 + 215, y0 + 65], fill=INK)
    d.ellipse([x0 + 265, y0 + 35, x0 + 295, y0 + 65], fill=INK)
    d.arc([x0 + 210, y0 + 58, x0 + 270, y0 + 92], 0, 180, fill=INK, width=5)
    d.line([x0 + 240, y0 + 112, x0 + 240, y0 + 138], fill=WHITE, width=4)
    for cx, cy, c in ((60, 40, RED), (420, 32, (255, 200, 40)),
                      (90, 115, WHITE), (400, 125, (255, 120, 120)),
                      (40, 150, (255, 200, 40)), (450, 80, WHITE)):
        d.ellipse([x0 + cx, y0 + cy, x0 + cx + 14, y0 + cy + 14], fill=c)
    d.ellipse([x0 + 90, y0 + 140, x0 + 150, y0 + 170], fill=(220, 60, 60))
    d.rectangle([x0 + 330, y0 + 140, x0 + 390, y0 + 170], fill=(240, 240, 235))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead.
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.rectangle([0, 168, W, 174], fill=RED)
    d.text((W // 2, 30), "29 NOVEMBER 2026", font=font(SERIF_B, 72),
           fill=WHITE, anchor="ma")
    d.text((W // 2, 118), "THE WORLD IN ONE DAY  •  SUNDAY",
           font=font(SERIF, 26), fill=(200, 210, 235), anchor="ma")

    panels = [
        (panel1, "TAIWAN VOTES — KMT WINS LOCAL POLLS; NUCLEAR VOTE PASSES", (23, 120, 110)),
        (panel2, "WAR RETURNS TO IRAN — STRIKES HIT; MINES BLAST TANKERS", (178, 34, 34)),
        (panel3, "SPAIN VOTES IN SNAP GENERAL ELECTION", (198, 148, 32)),
        (panel4, "SCHOOL BLAST IN AFGHANISTAN — 10 KILLED, 110 HURT", (96, 110, 130)),
        (panel5, "5.0 EARTHQUAKE SHAKES LOS ANGELES", (88, 62, 120)),
        (panel6, "MACY'S 100TH PARADE MARCHES AT LAST", (30, 110, 160)),
    ]
    gx, gy = 16, 190
    pw, ph, gap = 488, 258, 16
    for i, (draw_fn, caption, accent) in enumerate(panels):
        col, row = i % 2, i // 2
        x0 = gx + col * (pw + gap)
        y0 = gy + row * (ph + gap)
        box = (x0, y0, x0 + pw, y0 + ph)
        d.rectangle([x0 - 2, y0 - 2, x0 + pw + 2, y0 + ph + 2], fill=INK)
        draw_fn(d, box)
        caption_block(d, box, caption, accent)

    d.text((W // 2, H - 22), "Six stories from Sunday 29 November 2026 — sources: Reuters, AFP, AP",
           font=font(SERIF, 16), fill=(90, 90, 90), anchor="ma")
    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
