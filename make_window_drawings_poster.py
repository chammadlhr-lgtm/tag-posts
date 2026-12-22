import asyncio, pathlib
from PIL import Image
from playwright.async_api import async_playwright
OUT=pathlib.Path("/home/claude/tag-posts/posters")
G="#e8b84b"; FR="#dfe5ee"; GL="rgba(150,200,240,.22)"
def refl(x,y,w,h):
    return f"<g clip-path='url(#c{x}_{y})'><clipPath id='c{x}_{y}'><rect x='{x}' y='{y}' width='{w}' height='{h}'/></clipPath><line x1='{x+w*.15}' y1='{y+h*.45}' x2='{x+w*.55}' y2='{y}' stroke='#fff' opacity='.22' stroke-width='9'/><line x1='{x+w*.3}' y1='{y+h*.7}' x2='{x+w*.85}' y2='{y}' stroke='#fff' opacity='.15' stroke-width='5'/></g>"
def frame(x,y,w,h,t=12):
    return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='#9aa6b6'/>"
            f"<rect x='{x+t}' y='{y+t}' width='{w-2*t}' height='{h-2*t}' fill='#1c2c47'/>")
def pane(x,y,w,h,sash=8):
    # sash frame with glass
    return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{FR}'/>"
            f"<rect x='{x+sash}' y='{y+sash}' width='{w-2*sash}' height='{h-2*sash}' fill='#2a4468'/>"
            f"<rect x='{x+sash}' y='{y+sash}' width='{w-2*sash}' height='{h-2*sash}' fill='{GL}'/>"+refl(x+sash,y+sash,w-2*sash,h-2*sash))
def bead(x,y,w,h):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='#2a4468'/><rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{GL}'/>"+refl(x,y,w,h)
def tri(x,y,w,h,side):
    if side=='L': pts=f"{x+w},{y} {x},{y+h/2} {x+w},{y+h}"
    else: pts=f"{x},{y} {x+w},{y+h/2} {x},{y+h}"
    return f"<polygon points='{pts}' fill='none' stroke='#fff' stroke-width='3' stroke-dasharray='12 8'/>"
W,H=380,300
def sliding():
    s=frame(0,0,W,H)
    s+=pane(12,12,(W-24)/2+6,H-24)           # fixed
    sx=12+(W-24)/2-6
    s+=pane(sx,12,(W-24)/2+6,H-24)           # sliding
    # mesh hatch in front of sliding
    s+=f"<clipPath id='mc'><rect x='{sx+8}' y='20' width='{W-sx-28}' height='{H-40}'/></clipPath><g clip-path='url(#mc)' stroke='#5fbf6a' stroke-width='1.6' opacity='.55'>"+"".join(f"<line x1='{sx+8+i*14}' y1='{20}' x2='{sx+8+i*14-60}' y2='{H-20}'/>" for i in range(0,20) if sx+8+i*14<W-20)+"</g>"
    s+=f"<line x1='{sx+30}' y1='{H/2}' x2='{W-34}' y2='{H/2}' stroke='{G}' stroke-width='5'/><polygon points='{W-34},{H/2-12} {W-14},{H/2} {W-34},{H/2+12}' fill='{G}'/>"
    return s
def fixed():
    return frame(0,0,W,H)+bead(12,12,W-24,H-24)
def openable():
    s=frame(0,0,W,H)+pane(12,12,W-24,H-24,10)
    s+=tri(26,26,W-52,H-52,'L')
    s+=f"<rect x='{W-34}' y='{H/2-22}' width='8' height='44' rx='3' fill='{G}'/>"
    return s
def combo():
    th=90
    s=frame(0,0,W,H)
    s+=bead(12,12,W-24,th-12)                 # fixed top
    s+=f"<rect x='12' y='{th}' width='{W-24}' height='12' fill='#9aa6b6'/>"  # transom
    ph=H-th-12-12
    s+=pane(12,th+12,(W-24)/2+6,ph+0)
    s+=pane(12+(W-24)/2-6,th+12,(W-24)/2+6,ph)
    s+=f"<line x1='{W/2+20}' y1='{th+12+ph/2}' x2='{W-40}' y2='{th+12+ph/2}' stroke='{G}' stroke-width='5'/><polygon points='{W-40},{th+12+ph/2-11} {W-22},{th+12+ph/2} {W-40},{th+12+ph/2+11}' fill='{G}'/>"
    return s
def card(x,y,title,body,svg,tag):
    return (f"<g transform='translate({x},{y})'><rect width='452' height='330' fill='#243452' rx='6'/><rect width='452' height='5' fill='{G}'/>"
            f"<g transform='translate(36,30) scale(.9)'>{svg}</g>"
            f"<text x='36' y='322' fill='#fff' font-size='1' /></g>")
cards=[("Sliding","One fixed, one sliding sash with mesh",sliding()),("Fixed","Fixed glass for full light and view",fixed()),
       ("Openable","Hinged sash, dashed lines = opening",openable()),("Combination","Fixed glass on top, sliding below",combo())]
body=""
pos=[(64,380),(564,380),(64,790),(564,790)]
for (t,d,s),(x,y) in zip(cards,pos):
    body+=(f"<div class='c' style='left:{x}px;top:{y}px'><svg viewBox='0 0 380 300' width='380' height='300' style='display:block'><g transform='translate(0,0)'>{s}</g></svg></div>"
           f"<div class='t' style='left:{x}px;top:{y+314}px'><b>{t}</b><i>{d}</i></div>")
CSS="""html,body{margin:0;width:1080px;height:1350px;overflow:hidden}
.ad{position:relative;width:1080px;height:1350px;font-family:Inter,'Noto Sans','DejaVu Sans',Arial,sans-serif;color:#fff;background:linear-gradient(160deg,#0b1220 0%,#16233b 55%,#1f3358 100%)}
.brand{position:absolute;left:64px;top:56px;font-size:60px;font-weight:900;letter-spacing:7px;color:#e8b84b}
.bs{position:absolute;left:66px;top:128px;font-size:22px;font-weight:600;letter-spacing:3px;color:#c9d1dc}
.kick{position:absolute;right:64px;top:74px;font-size:24px;font-weight:700;letter-spacing:5px;color:#e8b84b}
h1{position:absolute;left:64px;top:185px;margin:0;font-size:92px;line-height:1.02;font-weight:900}
h1 span{color:#e8b84b}
.rule{position:absolute;left:64px;top:290px;width:952px;height:3px;background:#e8b84b;opacity:.7}
.c{position:absolute;width:452px;height:300px}
.t{position:absolute;width:452px}
.t b{display:block;font-size:34px;font-weight:800}.t i{display:block;font-style:normal;font-size:23px;color:#c9d1dc;margin-top:2px}
.sub{position:absolute;left:64px;top:312px;font-size:28px;font-weight:700;color:#fff}
.foot{position:absolute;left:0;right:0;bottom:0;height:130px;background:#e8b84b;color:#0b1220}
.foot .cta{position:absolute;left:64px;top:30px;font-size:52px;font-weight:900}
.foot .ad2{position:absolute;right:64px;top:42px;font-size:30px;font-weight:700;text-align:right;line-height:1.25}"""
html=f"""<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='ad'>
<div class='brand'>TAG</div><div class='bs'>TARIQ ALUMINUM &amp; GLASS</div><div class='kick'>WINDOW TYPES</div>
<h1>Aluminium <span>windows</span></h1><div class='rule'></div><div class='sub'>Send us your sizes. We will help you choose.</div>{body}
<div class='foot'><div class='cta'>Call 0321 4001777</div><div class='ad2'>Tariq Aluminum &amp; Glass<br>Ghazi Road, Lahore</div></div></div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        hp=OUT/"tmp.html"; hp.write_text(html); await pg.goto("file://"+str(hp)); await pg.wait_for_timeout(300)
        await pg.screenshot(path=str(OUT/"tmp.png")); hp.unlink()
        Image.open(OUT/"tmp.png").convert("RGB").save(OUT/"info_07_window_types_drawings.jpg",quality=92); (OUT/"tmp.png").unlink()
        await b.close()
asyncio.run(main())
