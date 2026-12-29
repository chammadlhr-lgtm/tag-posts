# Poster from a real frame of owner's reel_02 (floor-to-ceiling black sliding doors). Usage: python3 make_poster_reel02_sliding.py frame.png out.jpg
import sys
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB").crop((0, 0, 720, 896)).resize((1080, 1344), Image.LANCZOS)
c = Image.new("RGB", (1080, 1350)); c.paste(im, (0, 0))
ov = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for y in range(1350):
    if y < 190: d.line([(0, y), (1080, y)], fill=(0, 0, 0, int(150 * (1 - y / 190))))
    if y > 1130: d.line([(0, y), (1080, y)], fill=(0, 0, 0, int(215 * (y - 1130) / 220)))
c = Image.alpha_composite(c.convert("RGBA"), ov); d = ImageDraw.Draw(c)
def f(b, s):
    for p in (["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"] if b else ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]):
        return ImageFont.truetype(p, s)
d.text((56, 48), "TAG", font=f(1, 52), fill=(255, 255, 255, 255))
t = "Call 0321 4001777 | Ghazi Road, Lahore"
w = d.textlength(t, font=f(1, 40))
d.text(((1080 - w) / 2, 1262), t, font=f(1, 40), fill=(255, 255, 255, 255))
c.convert("RGB").save(out, quality=92)
