import asyncio, pathlib
from playwright.async_api import async_playwright

OUT = pathlib.Path("/home/claude/tag/out")
OUT.mkdir(parents=True, exist_ok=True)

FONT = "Inter, 'Noto Sans', 'DejaVu Sans', 'Liberation Sans', Arial, sans-serif"

BASE = """
html,body{margin:0;width:1080px;height:1350px;overflow:hidden}
.ad{position:relative;width:1080px;height:1350px;font-family:%s;color:#fff;overflow:hidden}
.brand{position:absolute;left:72px;top:72px;font-size:64px;font-weight:900;letter-spacing:8px;color:%s}
.sub{position:absolute;left:72px;top:150px;font-size:28px;font-weight:500;letter-spacing:3px;color:#c9d1dc}
h1{margin:0;font-size:116px;line-height:1.04;font-weight:900}
h1 span{color:%s}
p{margin:40px 0 0;font-size:48px;line-height:1.25;font-weight:500;color:#dbe3ee}
.copy{position:absolute;left:72px;top:380px;width:936px}
.cta{position:absolute;left:72px;bottom:150px;padding:26px 48px;border-radius:999px;background:%s;color:#111;font-size:46px;font-weight:900}
.addr{position:absolute;left:72px;bottom:80px;font-size:32px;font-weight:500;color:#c9d1dc}
"""

def page(bg, accent, extra_css, body):
    css = BASE % (FONT, accent, accent, accent) + extra_css
    return f"<html><head><meta charset='utf-8'><style>{css}.ad{{background:{bg}}}</style></head><body><div class='ad'>{body}</div></body></html>"

HEAD = "<div class='brand'>TAG</div><div class='sub'>TARIQ ALUMINUM &amp; GLASS</div>"
FOOT = "<div class='cta'>Call 0321 4001777</div><div class='addr'>Ghazi Road, Lahore</div>"

posters = {}

# 1 windows (navy / gold)
posters["01_windows"] = page(
    "linear-gradient(160deg,#0b1220 0%,#16233b 55%,#1f3358 100%)", "#f2b84b",
    ".glass{position:absolute;right:-480px;top:230px;width:560px;height:780px;transform:skewX(-8deg);border:10px solid #8f9bad;border-radius:6px;background:linear-gradient(135deg,rgba(255,255,255,.18),rgba(120,170,230,.08) 60%,rgba(255,255,255,.03))}",
    HEAD + "<div class='glass'></div><div class='copy'><h1>Aluminium<br><span>Glass</span> Windows</h1><p>Every type of glass available</p></div>" + FOOT)

# 2 black & brown glass (charcoal / bronze)
posters["02_black_brown_glass"] = page(
    "linear-gradient(135deg,#0c1519 0%,#142129 50%,#1c2f3a 100%)", "#7fd1e8",
    ".p1{position:absolute;right:90px;top:210px;width:260px;height:300px;background:linear-gradient(160deg,#7fb6c9,#3d7f95);border:8px solid #3b3b42;border-radius:6px}"
    ".p3{position:absolute;right:710px;top:290px;width:200px;height:220px;background:linear-gradient(160deg,#cfd8dc,#8a969c);border:8px solid #3b3b42;border-radius:6px}.p2{position:absolute;right:400px;top:250px;width:260px;height:260px;background:linear-gradient(160deg,#9aa6ad,#5c676e);border:8px solid #3b3b42;border-radius:6px}",
    HEAD + "<div class='p1'></div><div class='p2'></div><div class='p3'></div><div class='copy' style='top:590px'><h1>Every<br><span>Type</span> of<br>Glass</h1><p>Call us for the glass you need</p></div>" + FOOT.replace("bottom:150px", "bottom:150px"))

# 3 call us (gold block)
posters["03_call_us"] = page(
    "#f2b84b", "#0b1220",
    ".ad{color:#0b1220}.sub{color:#2a2a2a}p{color:#1a1a1a}.cta{background:#0b1220;color:#f2b84b}.addr{color:#1a1a1a}.big{position:absolute;left:72px;top:380px;width:936px}.num{margin-top:60px;font-size:120px;font-weight:900;letter-spacing:2px}",
    HEAD + "<div class='big'><h1 style='color:#0b1220'>Need new<br>windows<br>or glass?</h1><div class='num'>0321 4001777</div><p>Call or visit us on Ghazi Road, Lahore</p></div>")
posters["03_call_us"] = posters["03_call_us"].replace("<div class='cta'>Call 0321 4001777</div>", "")

# 4 since 1987
posters["04_since_1987"] = page(
    "linear-gradient(160deg,#10231c 0%,#143329 55%,#1c4a3a 100%)", "#f2b84b",
    ".yr{font-size:300px;font-weight:900;line-height:1;color:#f2b84b;letter-spacing:-6px}.lab{font-size:56px;font-weight:700;letter-spacing:10px;color:#dbe3ee}",
    HEAD + "<div class='copy' style='top:430px'><div class='lab'>SINCE</div><div class='yr'>1987</div><p>Aluminium &amp; glass work in Lahore</p></div>" + FOOT)


posters["05_send_your_size"] = page(
    "linear-gradient(160deg,#0b1220 0%,#16233b 55%,#1f3358 100%)", "#f2b84b",
    ".box{position:absolute;right:72px;top:250px;width:300px;height:300px;border:10px dashed #8f9bad;border-radius:8px}.dim{position:absolute;right:72px;top:570px;width:300px;text-align:center;font-size:34px;font-weight:700;color:#c9d1dc}",
    HEAD + "<div class='box'></div><div class='dim'>width x height</div><div class='copy' style='top:620px'><h1>Send us<br>your <span>size</span></h1><p>Width x height of your window opening</p></div>" + FOOT)

posters["06_aluminium_glass"] = page(
    "linear-gradient(160deg,#101216 0%,#1d2229 55%,#2a313b 100%)", "#7fd1e8",
    ".bar{position:absolute;left:72px;top:360px;width:160px;height:12px;background:#7fd1e8}",
    HEAD + "<div class='bar'></div><div class='copy' style='top:420px'><h1>Windows.<br><span>Glass.</span><br>Aluminium.</h1><p>Aluminium glass windows and every type of glass</p></div>" + FOOT)

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in posters.items():
            await pg.set_content(html)
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT / f"TAG poster {name}.png"))
            print("done", name)
        await b.close()

asyncio.run(main())
