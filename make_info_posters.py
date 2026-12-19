import asyncio, pathlib
from PIL import Image
from playwright.async_api import async_playwright
OUT=pathlib.Path("/home/claude/tag-posts/posters")
CSS="""
html,body{margin:0;width:1080px;height:1350px;overflow:hidden}
.ad{position:relative;width:1080px;height:1350px;font-family:Inter,'Noto Sans','DejaVu Sans',Arial,sans-serif;color:#fff;background:linear-gradient(160deg,#0b1220 0%,#16233b 55%,#1f3358 100%)}
.brand{position:absolute;left:64px;top:56px;font-size:60px;font-weight:900;letter-spacing:7px;color:#e8b84b}
.bs{position:absolute;left:66px;top:128px;font-size:22px;font-weight:600;letter-spacing:3px;color:#c9d1dc}
.kick{position:absolute;right:64px;top:74px;font-size:24px;font-weight:700;letter-spacing:5px;color:#e8b84b}
h1{position:absolute;left:64px;top:200px;margin:0;font-size:92px;line-height:1.02;font-weight:900;width:952px}
h1 span{color:#e8b84b}
.rule{position:absolute;left:64px;top:412px;width:952px;height:3px;background:#e8b84b;opacity:.7}
.step{position:absolute;left:64px;width:580px}
.num{position:absolute;left:0;top:-6px;font-size:64px;font-weight:300;color:#e8b84b}
.st{margin-left:104px}
.st b{display:block;font-size:38px;font-weight:800;margin-bottom:6px}
.st i{display:block;font-style:normal;font-size:28px;line-height:1.3;color:#c9d1dc}
.panel{position:absolute;right:40px;top:470px;width:380px;height:700px}
.foot{position:absolute;left:0;right:0;bottom:0;height:150px;background:#e8b84b;color:#0b1220}
.foot .cta{position:absolute;left:64px;top:36px;font-size:52px;font-weight:900}
.foot .ad2{position:absolute;right:64px;top:50px;font-size:30px;font-weight:700;text-align:right;line-height:1.25}
.chk{position:absolute;left:64px;width:952px;font-size:42px;font-weight:700}
.chk div{display:flex;align-items:center;margin-bottom:34px;background:rgba(255,255,255,.07);border-left:8px solid #e8b84b;padding:32px 32px;border-radius:6px}
.chk span{color:#e8b84b;font-size:44px;margin-right:24px}
.chk small{display:block;font-size:28px;font-weight:500;color:#c9d1dc;margin-top:4px}
"""
FOOT="<div class='foot'><div class='cta'>Call 0321 4001777</div><div class='ad2'>Tariq Aluminum &amp; Glass<br>Ghazi Road, Lahore</div></div>"
HEAD="<div class='brand'>TAG</div><div class='bs'>TARIQ ALUMINUM &amp; GLASS</div>"
DIAG="""<svg class='panel' viewBox='0 0 380 700'><g transform='translate(40,0)'>
<g stroke='#e8b84b' stroke-width='3' fill='none'>
<line x1='30' y1='40' x2='310' y2='40'/><line x1='30' y1='28' x2='30' y2='52'/><line x1='310' y1='28' x2='310' y2='52'/>
<line x1='10' y1='90' x2='10' y2='420'/><line x1='-2' y1='90' x2='22' y2='90'/><line x1='-2' y1='420' x2='22' y2='420'/></g>
<text x='170' y='30' fill='#e8b84b' font-size='24' font-weight='800' text-anchor='middle' letter-spacing='4'>WIDTH</text>
<text fill='#e8b84b' font-size='24' font-weight='800' text-anchor='middle' letter-spacing='4' transform='translate(-18,255) rotate(-90)'>HEIGHT</text>
<rect x='50' y='90' width='260' height='330' fill='rgba(160,200,240,.12)' stroke='#dfe5ee' stroke-width='8'/>
<line x1='180' y1='90' x2='180' y2='420' stroke='#dfe5ee' stroke-width='6'/>
<line x1='80' y1='130' x2='130' y2='80' stroke='#fff' opacity='.25' stroke-width='6'/>
<text x='170' y='480' fill='#c9d1dc' font-size='24' text-anchor='middle'>Width and height</text>
<text x='170' y='512' fill='#c9d1dc' font-size='24' text-anchor='middle'>of the opening</text></g></svg>"""
def steps(items,top=470,gap=165):
    s=""
    for i,(a,b) in enumerate(items):
        s+=f"<div class='step' style='top:{top+i*gap}px'><div class='num'>0{i+1}</div><div class='st'><b>{a}</b><i>{b}</i></div></div>"
    return s
P={}
P["info_01_how_to_get_a_quotation"]=(HEAD+"<div class='kick'>QUOTATION GUIDE</div><h1>How to get a <span>quotation</span></h1><div class='rule'></div>"
 +steps([("Measure each opening","Width and height of every window and door."),("Take a photo","One photo of each opening, or your house drawings."),("Tell us what you want","Window or door type, and the glass you need."),("Call us","0321 4001777. We will prepare your quotation.")])+DIAG+FOOT)
P["info_02_how_to_measure"]=(HEAD+"<div class='kick'>MEASURING TIP</div><h1>How to <span>measure</span> your opening</h1><div class='rule'></div>"
 +steps([("Width","Measure the opening from side to side."),("Height","Measure the opening from top to bottom."),("Units","Feet, inches or mm: just tell us which."),("Note the room","Bedroom, kitchen, lounge. It helps us plan.")])+DIAG+FOOT)
P["info_03_what_to_send"]=(HEAD+"<div class='kick'>BEFORE YOU CALL</div><h1>What to <span>tell us</span></h1><div class='rule'></div>"
 +"<div class='chk' style='top:440px'><div><span>✓</span><p style='margin:0'>Size of each opening<small>Width x height, with the unit</small></p></div>"
 "<div><span>✓</span><p style='margin:0'>Windows or doors?<small>And how many of each</small></p></div>"
 "<div><span>✓</span><p style='margin:0'>Glass you want<small>We can supply every type of glass</small></p></div>"
 "<div><span>✓</span><p style='margin:0'>A photo of the opening<small>Or your house drawings</small></p></div></div>"+FOOT)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for n,body in P.items():
            html=f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='ad'>{body}</div></body></html>"
            hp=OUT/f"{n}.html"; hp.write_text(html); await pg.goto("file://"+str(hp)); await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT/f"{n}.png")); hp.unlink()
            Image.open(OUT/f"{n}.png").convert("RGB").save(OUT/f"{n}.jpg",quality=92); (OUT/f"{n}.png").unlink(); print(n)
        await b.close()
asyncio.run(main())
