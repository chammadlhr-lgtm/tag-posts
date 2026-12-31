import sys, random
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1]
W, H = 1080, 1350
c = Image.new("RGB", (W, H), (11, 18, 32)); d = ImageDraw.Draw(c)
for y in range(H):  # soft vertical gradient
    t = y / H; d.line((0, y, W, y), fill=(int(11+14*t), int(18+22*t), int(32+40*t)))
random.seed(7)
for _ in range(70):  # small gold sparkles
    x, y, r = random.randint(40, W-40), random.randint(180, 1000), random.choice([2, 3, 4])
    d.ellipse((x-r, y-r, x+r, y+r), fill=(242, 184, 75))
GOLD = (242, 184, 75); WHITE = (255, 255, 255)
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f = lambda s: ImageFont.truetype(B, s)
def ctr(text, y, font, fill):
    w = d.textlength(text, font=font); d.text(((W-w)/2, y), text, font=font, fill=fill)
d.text((60, 50), "TAG", font=f(64), fill=GOLD)
d.text((60, 128), "TARIQ ALUMINUM & GLASS", font=f(22), fill=(230, 235, 242))
d.rectangle((90, 260, W-90, 1020), outline=GOLD, width=4)  # window-style frame
d.rectangle((110, 280, W-110, 1000), outline=(242, 184, 75), width=1)
d.line((W/2, 260, W/2, 1020), fill=GOLD, width=2)
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
o.rectangle((140, 400, W-140, 880), fill=(11, 18, 32, 235)); c = Image.alpha_composite(c.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(c)
ctr("HAPPY", 430, f(90), WHITE)
ctr("NEW YEAR", 540, f(110), GOLD)
ctr("2027", 690, f(150), WHITE)
ctr("More clear glass. Stronger doors.", 1065, f(38), WHITE)
ctr("A bright year to you from the TAG team.", 1120, f(30), (230, 235, 242))
d.rectangle((0, 1190, W, H), fill=(11, 18, 32))
d.text((60, 1235), "Call 0321 4001777 | Ghazi Road, Lahore", font=f(42), fill=WHITE)
c.save(out, quality=92)
