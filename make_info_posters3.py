import asyncio, pathlib
from PIL import Image
from playwright.async_api import async_playwright
OUT = pathlib.Path("/home/claude/tag-posts/posters")
CSS = """
html,body{margin:0;width:1080px;height:1350px;overflow:hidden}
.ad{position:relative;width:1080px;height:1350px;font-family:Inter,'Noto Sans','DejaVu Sans',Arial,sans-serif;color:#fff;background:linear-gradient(160deg,#0b1220 0%,#16233b 55%,#1f3358 100%)}
.brand{position:absolute;left:64px;top:56px;font-size:60px;font-weight:900;letter-spacing:7px;color:#e8b84b}
.bs{position:absolute;left:66px;top:128px;font-size:22px;font-weight:600;letter-spacing:3px;color:#c9d1dc}
.kick{position:absolute;right:64px;top:74px;font-size:24px;font-weight:700;letter-spacing:5px;color:#e8b84b}
h1{position:absolute;left:64px;top:200px;margin:0;font-size:88px;line-height:1.02;font-weight:900;width:952px}
h1 span{color:#e8b84b}
.rule{position:absolute;left:64px;top:412px;width:952px;height:3px;background:#e8b84b;opacity:.7}
.foot{position:absolute;left:0;right:0;bottom:0;height:150px;background:#e8b84b;color:#0b1220}
.foot .cta{position:absolute;left:64px;top:36px;font-size:52px;font-weight:900}
.foot .ad2{position:absolute;right:64px;top:50px;font-size:30px;font-weight:700;text-align:right;line-height:1.25}
.rows{position:absolute;left:64px;top:450px;width:952px}
.rows .r{display:flex;align-items:center;margin-bottom:22px;background:rgba(255,255,255,.07);border-left:8px solid #e8b84b;border-radius:6px;padding:26px 30px}
.rows .n{font-size:58px;font-weight:900;color:#e8b84b;margin-right:28px;width:54px}
.rows b{display:block;font-size:37px;font-weight:800;margin-bottom:6px}
.rows i{display:block;font-style:normal;font-size:27px;line-height:1.3;color:#c9d1dc}
.nt{position:absolute;left:64px;width:952px;font-size:31px;font-weight:700;color:#c9d1dc}
.nt span{color:#e8b84b}
.grid{position:absolute;left:64px;top:450px;width:952px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px}
.g{box-sizing:border-box;background:rgba(255,255,255,.07);border-top:8px solid #e8b84b;border-radius:6px;padding:20px 20px 18px;height:290px;overflow:hidden}
.g .sw{height:96px;border-radius:4px;margin-bottom:14px;border:2px solid rgba(255,255,255,.35)}
.g h2{margin:0 0 6px;font-size:36px;font-weight:900}
.g p{margin:0;font-size:22px;line-height:1.28;color:#c9d1dc}
.clear{background:linear-gradient(120deg,rgba(190,225,255,.35),rgba(255,255,255,.08) 45%,rgba(190,225,255,.3));}
.tough{background:linear-gradient(120deg,rgba(150,215,200,.45),rgba(255,255,255,.10) 50%,rgba(150,215,200,.38))}
.lam{background:linear-gradient(120deg,rgba(190,225,255,.40),rgba(255,255,255,.14) 30%,rgba(190,225,255,.40) 60%,rgba(255,255,255,.08))}
.flut{background:repeating-linear-gradient(90deg,rgba(255,255,255,.55) 0 5px,rgba(120,160,210,.25) 5px 16px,rgba(255,255,255,.10) 16px 22px)}
.frost{background:radial-gradient(circle at 30% 30%,rgba(255,255,255,.55),rgba(220,230,245,.35));filter:blur(.4px)}
.tint{background:linear-gradient(120deg,rgba(60,70,80,.85),rgba(110,125,140,.55) 50%,rgba(60,70,80,.85))}
.vs{position:absolute;left:64px;top:450px;width:952px;display:flex;gap:28px}
.vs .c{flex:1;background:rgba(255,255,255,.07);border-top:8px solid #e8b84b;border-radius:6px;padding:26px 26px 20px}
.vs .sw{height:400px;border-radius:4px;border:3px solid rgba(255,255,255,.4);margin-bottom:20px}
.vs h2{margin:0 0 8px;font-size:46px;font-weight:900}
.vs p{margin:0;font-size:28px;line-height:1.3;color:#c9d1dc}
.scene{background:linear-gradient(180deg,#26364f,#2e4263);position:relative;overflow:hidden}
.scene .sil{position:absolute;left:0;right:0;bottom:0;height:90px;background:#101826}
"""
FOOT = "<div class='foot'><div class='cta'>Call 0321 4001777</div><div class='ad2'>Tariq Aluminum &amp; Glass<br>Ghazi Road, Lahore</div></div>"
HEAD = "<div class='brand'>TAG</div><div class='bs'>TARIQ ALUMINUM &amp; GLASS</div>"
def rows(items, top=450):
    s = f"<div class='rows' style='top:{top}px'>"
    for i, (a, b) in enumerate(items):
        s += f"<div class='r'><div class='n'>{i+1}</div><div><b>{a}</b><i>{b}</i></div></div>"
    return s + "</div>"
def mf(items, top=450):
    s = f"<div class='rows' style='top:{top}px'>"
    for m, f in items:
        s += (f"<div class='r' style='display:block'><i style='font-size:25px;color:#e8b84b;font-weight:800;letter-spacing:3px'>MYTH</i>"
              f"<b style='font-weight:600;color:#c9d1dc;text-decoration:line-through;text-decoration-color:#e8b84b'>{m}</b>"
              f"<i style='font-size:25px;color:#e8b84b;font-weight:800;letter-spacing:3px;margin-top:10px'>FACT</i><b style='margin-bottom:0'>{f}</b></div>")
    return s + "</div>"
def gcell(cls, name, txt):
    return f"<div class='g'><div class='sw {cls}'></div><h2>{name}</h2><p>{txt}</p></div>"

# sliding window elevation drawing
DRAW = """<svg style='position:absolute;left:64px;top:450px' width='952' height='520' viewBox='0 0 952 520'>
<g stroke='#e8b84b' stroke-width='3' fill='none'>
<line x1='90' y1='30' x2='862' y2='30'/><line x1='90' y1='18' x2='90' y2='42'/><line x1='862' y1='18' x2='862' y2='42'/>
<line x1='40' y1='90' x2='40' y2='470'/><line x1='28' y1='90' x2='52' y2='90'/><line x1='28' y1='470' x2='52' y2='470'/></g>
<text x='476' y='22' fill='#e8b84b' font-size='24' font-weight='800' text-anchor='middle' letter-spacing='5'>WIDTH</text>
<text fill='#e8b84b' font-size='24' font-weight='800' text-anchor='middle' letter-spacing='5' transform='translate(20,280) rotate(-90)'>HEIGHT</text>
<rect x='90' y='90' width='772' height='380' fill='#101826' stroke='#dfe5ee' stroke-width='14'/>
<rect x='104' y='104' width='400' height='352' fill='rgba(160,200,240,.16)' stroke='#dfe5ee' stroke-width='8'/>
<rect x='448' y='104' width='400' height='352' fill='rgba(160,200,240,.22)' stroke='#dfe5ee' stroke-width='8'/>
<line x1='150' y1='420' x2='250' y2='320' stroke='#fff' opacity='.25' stroke-width='9'/>
<line x1='500' y1='420' x2='600' y2='320' stroke='#fff' opacity='.25' stroke-width='9'/>
<g stroke='#e8b84b' stroke-width='6' fill='#e8b84b'>
<line x1='580' y1='280' x2='740' y2='280'/><polygon points='580,280 606,262 606,298' stroke='none'/>
<line x1='370' y1='230' x2='210' y2='230'/><polygon points='210,230 236,212 236,248' stroke='none'/></g>
<text x='476' y='510' fill='#c9d1dc' font-size='26' text-anchor='middle'>Two panels slide on a track, one past the other</text></svg>"""

# open-air scene for choose-one (clear vs fluted) with a plant-like silhouette behind
def vs(l_cls, l_t, l_p, r_cls, r_t, r_p):
    sc = "<div class='sw scene'><div class='sil'></div><div style='position:absolute;left:34%;top:46px;width:34%;height:240px;border-radius:50% 50% 8px 8px;background:#e8b84b;opacity:.55'></div><div style='position:absolute;inset:0' class='X'></div></div>"
    def card(cls, t, p):
        return (f"<div class='c'><div class='sw scene'><div class='sil'></div>"
                f"<div style='position:absolute;left:36%;top:50px;width:28%;height:230px;border-radius:50% 50% 8px 8px;background:#e8b84b;opacity:.75'></div>"
                f"<div class='{cls}' style='position:absolute;inset:0'></div></div><h2>{t}</h2><p>{p}</p></div>")
    return "<div class='vs'>" + card(l_cls, l_t, l_p) + card(r_cls, r_t, r_p) + "</div>"

P = {}
P["info_11_track_care"] = (HEAD + "<div class='kick'>CARE TIPS</div><h1>Keep your sliding <span>track clean</span></h1><div class='rule'></div>"
  + rows([("Clear the grit", "Dust and sand collect in the track. Wipe or vacuum it out."),
          ("Check the drain slots", "Keep the small slots open so water can leave."),
          ("Soft cloth on the glass", "Clean glass with a soft cloth. Skip the scraper."),
          ("Heavy to slide?", "Do not force it. Call us and we will look at it.")])
  + FOOT)
P["info_12_glass_words"] = (HEAD + "<div class='kick'>GLASS GUIDE</div><h1>Glass words, <span>explained</span></h1><div class='rule'></div>"
  + "<div class='grid'>"
  + gcell("clear", "Clear", "Plain glass. Full light, full view.")
  + gcell("tough", "Tempered", "Heat-treated, stronger than normal glass. Breaks into small pieces.")
  + gcell("lam", "Laminated", "Two layers bonded with a film. Holds together if it cracks.")
  + gcell("flut", "Fluted", "Vertical grooves. Lets light in, softens the view.")
  + gcell("frost", "Frosted", "A matte surface. Light comes in, the view is hidden.")
  + gcell("tint", "Tinted", "Coloured glass. Cuts glare and softens daylight.")
  + "</div><div class='nt' style='top:1090px'>We can supply <span>every type of glass.</span> Tell us where it goes.</div>" + FOOT)
P["info_13_window_sliding_drawing"] = (HEAD + "<div class='kick'>WINDOW GUIDE</div><h1>The <span>sliding</span> window</h1><div class='rule'></div>"
  + DRAW + "<div class='nt' style='top:1000px;font-size:33px;color:#fff'>To quote it, send us:</div>"
  + "<div class='nt' style='top:1050px;line-height:1.45'><span>1.</span> Width x height of the opening &nbsp; <span>2.</span> How many panels<br><span>3.</span> The glass you want &nbsp; <span>4.</span> A photo of the opening</div>" + FOOT)
P["info_14_myth_or_fact"] = (HEAD + "<div class='kick'>MYTH OR FACT</div><h1>Window <span>myths</span></h1><div class='rule' style='top:320px'></div>"
  + mf([("The old window size is the size to order.", "Measure the opening in the wall, not the old window."),
        ("Any glass works anywhere.", "A bathroom, a railing and a door each need different glass."),
        ("One number is enough.", "We need width x height. A photo helps too.")], top=360)
  + FOOT)
P["info_15_clear_or_fluted"] = (HEAD + "<div class='kick'>YOU CHOOSE</div><h1>Clear or <span>fluted?</span></h1><div class='rule'></div>"
  + vs("clear", "Clear", "Open and bright. You see everything beyond it.", "flut", "Fluted", "Soft and textured. Light passes, the view blurs.")
  + "<div class='nt' style='top:1120px'>Which would you pick for a partition? <span>Tell us below.</span></div>" + FOOT)
P["info_16_weather_checks"] = (HEAD + "<div class='kick'>SEASON TIPS</div><h1>4 window <span>checks</span></h1><div class='rule'></div>"
  + rows([("Track", "Is it free of dust and grit?"), ("Drain slots", "Are the small slots open?"),
          ("Closing", "Does the sash close fully and lock?"), ("Hardware", "Does it move smoothly, without a scrape?")], top=450)
  + FOOT)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in P.items():
            await pg.set_content(f"<html><head><style>{CSS}</style></head><body><div class='ad'>{html}</div></body></html>")
            await pg.screenshot(path=f"/tmp/{name}.png")
            Image.open(f"/tmp/{name}.png").convert("RGB").save(OUT / f"{name}.jpg", quality=92)
            print(name)
        await b.close()
asyncio.run(main())
