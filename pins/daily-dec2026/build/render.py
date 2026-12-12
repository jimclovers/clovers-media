import sys
sys.path.insert(0, '/tmp/pins')
from PIL import Image, ImageDraw, ImageFont, ImageOps
from data import G, P, KICK
import os

W, H = 1000, 1500
CREAM = (250, 246, 238)
GREEN = (27, 61, 43)
TEAL = (38, 110, 80)
GOLD = (233, 176, 40)
TEXT = (51, 51, 51)
FONT = '/tmp/pins/fonts/Cabin.ttf'

def font(size, weight='Regular'):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_name(weight)
    return f

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines

logo = Image.open('/tmp/pins/logo.png').convert('RGBA')
logo.thumbnail((330, 100))

def make(photo, kicker, headline, bullets, guide, out):
    im = Image.new('RGB', (W, H), CREAM)
    ph = Image.open(f'/tmp/pins/photos/{photo}.jpg').convert('RGB')
    ph = ImageOps.exif_transpose(ph)
    ph = ImageOps.fit(ph, (W, 820), Image.LANCZOS, centering=(0.5, 0.45))
    im.paste(ph, (0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 780, W, H + 60], radius=48, fill=CREAM)
    x = 64; y = 840
    kf = font(28, 'Bold')
    # letter-spaced kicker
    cx = x
    for ch in kicker:
        d.text((cx, y), ch, font=kf, fill=TEAL)
        cx += d.textlength(ch, font=kf) + 3
    y += 56
    hsize = 64
    while True:
        hf = font(hsize, 'Bold')
        lines = wrap(d, headline, hf, W - 2 * x)
        if len(lines) <= 2 or hsize <= 50:
            break
        hsize -= 4
    for ln in lines:
        d.text((x, y), ln, font=hf, fill=GREEN)
        y += int(hsize * 1.12)
    y += 22
    bf = font(34 if len(bullets) <= 3 else 32)
    for b in bullets:
        blines = wrap(d, b, bf, W - 2 * x - 44)
        d.ellipse([x, y + 12, x + 22, y + 34], fill=GOLD)
        for bl in blines:
            d.text((x + 44, y), bl, font=bf, fill=TEXT)
            y += 46
        y += 6
    if guide:
        d.rectangle([0, 1360, W, H], fill=GREEN)
        ff = font(46, 'Bold')
        t = 'Get it free: cloversgarden.com/freebook'
        if kicker.startswith('FOUR'):
            t = 'Get all four free: cloversgarden.com/freebook'
            ff = font(42, 'Bold')
        tw = d.textlength(t, font=ff)
        d.text(((W - tw) / 2, 1404), t, font=ff, fill=(255, 255, 255))
        assert y < 1350, (out, y)
    else:
        im.paste(logo, (x, 1360), logo)
        ff = font(28, 'Bold')
        t1 = 'Free gardening guides:'; t2 = 'cloversgarden.com/freebook'
        for i, t in enumerate([t1, t2]):
            tw = d.textlength(t, font=ff)
            d.text((W - x - tw, 1372 + i * 38), t, font=ff, fill=TEAL)
        assert y < 1345, (out, y)
    im.save(out, quality=90)

os.makedirs('/tmp/pins/out', exist_ok=True)
for k, g, photo, head, bul, *_ in G:
    make(photo, KICK[g], head, bul, True, f'/tmp/pins/out/guide-{k}.jpg')
for k, photo, handle, head, bul, *_ in P:
    make(photo, 'PLANT PROFILE', head, bul, False, f'/tmp/pins/out/plant-{k}.jpg')
print('ok')
