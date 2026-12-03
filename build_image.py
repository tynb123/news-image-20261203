"""Draw the 3 December 2026 world-news image (1024x768 PNG).

Deterministic: fixed layout, fixed fonts, no randomness, no timestamps.
Run: python3 build_image.py  -> writes entry.png next to this file.

Layout: a navy header with the date in huge type, then four rows.
Each row is one story: a coloured block holding one big number on the
left, and a short bold headline (one or two lines, no small print) on
the right. Nothing else on the image: no subtitles, no source lines,
no lists. The first design goal is legibility at ~300 px wide, so the
date and the four numbers are as large as the layout allows.

All facts and numbers come from the verified research file
~/workspace/makefun/newsimage03-research.md (3 December 2026):
- 4 people hurt by Houthi missile interception debris in Riyadh
  (Reuters, via Straits Times / Jerusalem Post / The Print)
- 44 years since the last North Korean state visit to China (1982)
  (Yonhap, via Free Malaysia Today / Arirang)
- 10:00 ET Senate Banking Committee hearing, Jensen Huang testifies
  (Senate Banking Committee notice, via Admiral Markets / Morningstar)
- 850 seats: Rajya Sabha votes on the Lok Sabha expansion plan
  (The Hindu / Times Now / Scroll)
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 768
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

NAVY = (15, 23, 42)
GOLD = (245, 158, 11)
INK = (17, 24, 39)
WHITE = (255, 255, 255)
DIVIDER = (229, 231, 235)

HEADER_H = 108
ROW_H = 165
NUM_W = 270
TEXT_X = NUM_W + 24
TEXT_W = W - TEXT_X - 28

# (big number, headline, block colour)
ROWS = [
    ("4", "Houthi missile intercepted over Riyadh, debris hits tower", (185, 28, 28)),
    ("44 yrs", "Kim heads home after first state visit to China in 44 years", (29, 78, 216)),
    ("10:00", "Nvidia's Huang testifies to Senate today", (15, 118, 110)),
    ("850", "India's upper house votes today on 850-seat plan", (76, 29, 149)),
]


def font(size):
    return ImageFont.truetype(BOLD, size)


def fit_font(draw, text, start, max_w, min_size=20):
    """Largest bold font size (<= start) at which text fits in max_w."""
    size = start
    while size > min_size and draw.textlength(text, font=font(size)) > max_w:
        size -= 1
    return font(size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_image():
    img = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(img)

    # Header: the date, huge, centred on navy.
    draw.rectangle([0, 0, W, HEADER_H], fill=NAVY)
    date_font = fit_font(draw, "3 DECEMBER 2026", 68, W - 40)
    draw.text((W / 2, HEADER_H / 2), "3 DECEMBER 2026",
              font=date_font, fill=WHITE, anchor="mm")
    draw.rectangle([0, HEADER_H - 5, W, HEADER_H], fill=GOLD)

    # Four story rows.
    y = HEADER_H
    for number, headline, colour in ROWS:
        # Coloured number block.
        draw.rectangle([0, y, NUM_W, y + ROW_H], fill=colour)
        num_font = fit_font(draw, number, 64, NUM_W - 24)
        draw.text((NUM_W / 2, y + ROW_H / 2), number,
                  font=num_font, fill=WHITE, anchor="mm")
        # Headline, shrunk only until it fits on two lines.
        size = 40
        while size >= 26:
            fnt = font(size)
            lines = wrap(draw, headline, fnt, TEXT_W)
            if len(lines) <= 2:
                break
            size -= 1
        line_h = int(size * 1.18)
        total_h = line_h * len(lines)
        ty = y + (ROW_H - total_h) / 2
        for line in lines:
            draw.text((TEXT_X, ty), line, font=fnt, fill=INK)
            ty += line_h
        # Thin divider between rows.
        draw.line([(0, y + ROW_H - 1), (W, y + ROW_H - 1)], fill=DIVIDER, width=1)
        y += ROW_H

    return img


def main():
    img = draw_image()
    img.save("entry.png", format="PNG")


if __name__ == "__main__":
    main()
