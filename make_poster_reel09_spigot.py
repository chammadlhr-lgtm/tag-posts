import sys
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
# keep the clean area above the burned-in info bar (bar starts ~y=900 of 1280)
im = im.crop((110, 235, 720, 880))
im = im.resize((1080, 1140), Image.LANCZOS)
c = Image.new("RGB", (1080, 1350), (11, 18, 32)); c.paste(im, (0, 0))
ov = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
d.rectangle((0, 1140, 1080, 1350), fill=(11, 18, 32, 255))
d.rectangle((0, 0, 1080, 170), fill=(11, 18, 32, 120))
c = Image.alpha_composite(c.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(c)
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
d.text((60, 50), "TAG", font=ImageFont.truetype(F, 64), fill=(242, 184, 75))
d.text((60, 128), "TARIQ ALUMINUM & GLASS", font=ImageFont.truetype(F, 22), fill=(230, 235, 242))
d.text((60, 1235), "Call 0321 4001777 | Ghazi Road, Lahore", font=ImageFont.truetype(F, 42), fill=(255, 255, 255))
c.save(out, quality=92)
