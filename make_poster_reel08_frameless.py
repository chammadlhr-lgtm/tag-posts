import sys
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
# clean area above the burned-in info bar
im = im.crop((30, 60, 720, 890)).resize((870, 1046), Image.LANCZOS)
c = Image.new("RGB", (1080, 1350), (11, 18, 32)); c.paste(im, (105, 190))
d = ImageDraw.Draw(c)
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
d.text((60, 36), "TAG", font=ImageFont.truetype(F, 64), fill=(242, 184, 75))
d.text((60, 114), "TARIQ ALUMINUM & GLASS", font=ImageFont.truetype(F, 22), fill=(230, 235, 242))
d.text((60, 1280), "Call 0321 4001777 | Ghazi Road, Lahore", font=ImageFont.truetype(F, 42), fill=(255, 255, 255))
c.save(out, quality=92)
