#!/usr/bin/env python3
"""Render a 1280x720 AI Hotsheet episode thumbnail in the Citrix look.
(Layout "A", chosen 2026-12-17 over a mint-field and a quote-first option: a
Cobalt 70 show bar on top, headline, then cut-out heads with speech bubbles.)

Cut-out heads (macOS Vision, on-device) at the bottom, speech bubbles with
real quotes from the episode, white Citrix logo top-left.

Usage:
  python3 scripts/podcast_thumbnail.py --ep 7 --out outputs/podcast/ep7-thumbnail.png \
      --left-still brian.png --right-still dave.png \
      --line1 "An IDE for" --line2 "knowledge work." \
      --left-quote "Right on direction,|wrong on speed." --right-quote "Have you even|read this?"

Stills: crop away any frame/border first. "|" in a quote is a line break.
Needs macOS (Swift + Vision), Pillow, and Funnel Display + Public Sans in
~/Library/Fonts (both open-source). Spec: podcast/bible.md, "Thumbnails".
"""
import argparse, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "podcast", "assets")
FONTS = os.path.expanduser("~/Library/Fonts/")
COBALT, MINT, WHITE, COBALT70 = (0, 69, 219), (113, 253, 149), (255, 255, 255), (0, 35, 110)
W, H, S = 1280, 720, 2  # S = supersampling factor
FACE_W, FACE_TOP = 230, 455  # same face size for both speakers; face-box top edge

def cutout(still, tmp):
    out = os.path.join(tmp, os.path.basename(still) + ".cut.png")
    r = subprocess.run(["swift", os.path.join(HERE, "podcast_cutout.swift"), still, out],
                       capture_output=True, text=True, check=True)
    m = re.search(r"face x0=(\d+) y0=(\d+) w=(\d+) h=(\d+)", r.stdout)
    if not m:
        sys.exit(f"no face found in {still}")
    return Image.open(out).convert("RGBA"), tuple(int(v) for v in m.groups())

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--ep", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--left-still", required=True)
    a.add_argument("--right-still", required=True)
    a.add_argument("--line1", required=True, help="white first line, sentence case")
    a.add_argument("--line2", required=True, help="mint spot-color line, ends with a period")
    a.add_argument("--left-quote", required=True)
    a.add_argument("--right-quote", required=True)
    a.add_argument("--names", default="with Brian Madden & Dave Brear")
    args = a.parse_args()

    im = Image.new("RGBA", (W * S, H * S), COBALT + (255,))
    dr = ImageDraw.Draw(im)

    def font(name, size, wght=None):
        f = ImageFont.truetype(FONTS + name, size * S)
        if wght:
            f.set_variation_by_axes([wght])
        return f

    def tracked(x, y, text, fnt, fill, size, track=-0.02, base=False):
        for i, ch in enumerate(text):
            dr.text((x * S, y * S), ch, font=fnt, fill=fill, anchor="ls" if base else "la")
            nxt = text[i + 1] if i + 1 < len(text) else ""
            adv = fnt.getlength(ch + nxt) - fnt.getlength(nxt) if nxt else fnt.getlength(ch)
            x += adv / S + track * size

    def twidth(text, fnt, size, track=-0.02):
        return sum(fnt.getlength(c) for c in text) / S + track * size * len(text)

    # heads, same face width, face tops aligned
    with tempfile.TemporaryDirectory() as tmp:
        for still, cx in ((args.left_still, 280), (args.right_still, 1000)):
            img, (fx, fy, fw, fh) = cutout(still, tmp)
            k = FACE_W / fw
            img = img.resize((int(img.width * k * S), int(img.height * k * S)), Image.LANCZOS)
            ox = int(cx * S - (fx + fw / 2) * k * S)
            oy = int(FACE_TOP * S - fy * k * S)
            layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
            layer.paste(img, (ox, oy), img)
            im = Image.alpha_composite(im, layer)
    dr = ImageDraw.Draw(im)

    # speech bubbles
    qf = font("FunnelDisplay-Medium.ttf", 40)
    def bubble(quote, x, y, tail_to):
        lines = quote.split("|")
        pad, lh = 34, 50
        w = max(twidth(l, qf, 40) for l in lines) + pad * 2
        h = lh * len(lines) + pad * 2 - 8
        dr.rounded_rectangle((x * S, y * S, (x + w) * S, (y + h) * S), radius=32 * S, fill=WHITE)
        tx, ty = tail_to
        side = 1 if tx > x + w / 2 else -1
        bx = x + w - 70 if side == 1 else x + 70
        dr.polygon([(bx * S, (y + h - 6) * S), ((bx + 56 * side) * S, (y + h - 6) * S), (tx * S, ty * S)], fill=WHITE)
        for i, l in enumerate(lines):
            tracked(x + pad, y + pad - 4 + i * lh, l, qf, COBALT70, 40)
        return w, h
    bubble(args.left_quote, 440, 372, (398, 598))
    bubble(args.right_quote, 510, 540, (915, 625))

    # show bar: one row, everything on a shared baseline: logo, show name, names, episode pill
    BAR, BASE = 104, 66
    dr = ImageDraw.Draw(im)
    dr.rectangle((0, 0, W * S, BAR * S), fill=COBALT70)
    logo = Image.open(os.path.join(ASSETS, "citrix-logo-white.png")).convert("RGBA")
    lw = 128
    logo = logo.resize((lw * S, int(logo.height * lw / logo.width * S)), Image.LANCZOS)
    im.alpha_composite(logo, (48 * S, BASE * S - logo.height + 2 * S))
    dr = ImageDraw.Draw(im)
    sf = font("FunnelDisplay-SemiBold.ttf", 50)
    tracked(214, BASE, "AI Hotsheet", sf, WHITE, 50, base=True)
    nx = 214 + twidth("AI Hotsheet", sf, 50) + 28
    tracked(nx, BASE, args.names, font("PublicSans-VariableFont_wght.ttf", 27, 400), (200, 215, 255), 27, 0, base=True)
    dr.rounded_rectangle((1040 * S, (BAR / 2 - 29) * S, 1232 * S, (BAR / 2 + 29) * S), radius=29 * S, fill=MINT)
    pf = font("FunnelDisplay-SemiBold.ttf", 36)
    label = f"Episode {args.ep}"
    tracked(1136 - twidth(label, pf, 36) / 2, BAR / 2 + 13, label, pf, COBALT70, 36, base=True)
    h1 = font("FunnelDisplay-SemiBold.ttf", 92)
    tracked(48, 152, args.line1, h1, WHITE, 92)
    tracked(48, 246, args.line2, h1, MINT, 92)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    im.convert("RGB").resize((W, H), Image.LANCZOS).save(args.out)
    print("wrote", args.out)

if __name__ == "__main__":
    sys.exit(main())
