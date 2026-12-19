import asyncio, sys, pathlib
from PIL import Image
from playwright.async_api import async_playwright
# usage: make_branded_door.py edited.jpg out.png "Headline white" "Headline gold" "Sub line" [shift_up]
src,out,h1,h2,sub=sys.argv[1:6]; shift=int(sys.argv[6]) if len(sys.argv)>6 else 120
im=Image.open(src).convert("RGB"); W,H=im.size; s=1080/W
im=im.resize((1080,int(H*s)),Image.LANCZOS)
y=min(shift,im.size[1]-1350) if im.size[1]>1350 else 0
canvas=Image.new("RGB",(1080,1350),(20,24,34)); canvas.paste(im.crop((0,y,1080,y+min(1350,im.size[1]-y))),(0,0))
bg=pathlib.Path(out).with_suffix(".bg.jpg"); canvas.save(bg,quality=93)
html=f"""<html><head><meta charset='utf-8'><style>
html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}
.ad{{position:relative;width:1080px;height:1350px;font-family:Inter,'Noto Sans','DejaVu Sans',Arial,sans-serif;color:#fff;background:url(file://{bg.resolve()}) center/cover}}
.top{{position:absolute;left:0;right:0;top:0;height:200px;background:linear-gradient(to bottom,rgba(8,12,22,.75),rgba(8,12,22,0))}}
.shade{{position:absolute;left:0;right:0;bottom:0;height:330px;background:linear-gradient(to top,rgba(8,12,22,.97) 0%,rgba(8,12,22,.9) 60%,rgba(8,12,22,0) 100%)}}
.brand{{position:absolute;left:56px;top:40px;font-size:64px;font-weight:900;letter-spacing:7px;color:#e8b84b;text-shadow:0 2px 8px #000}}
.bs{{position:absolute;left:58px;top:114px;font-size:22px;font-weight:600;letter-spacing:3px;color:#fff;text-shadow:0 2px 6px #000}}
h1{{position:absolute;left:56px;top:1078px;margin:0;font-size:62px;line-height:1.05;font-weight:900}} h1 span{{color:#e8b84b}}
.sub{{position:absolute;left:58px;top:1156px;font-size:28px;font-weight:500;color:#dfe5ee}}
.cta{{position:absolute;left:56px;bottom:44px;padding:16px 36px;border-radius:999px;background:#e8b84b;color:#111;font-size:36px;font-weight:900}}
.addr{{position:absolute;right:56px;bottom:62px;font-size:28px;font-weight:600;color:#dfe5ee}}
</style></head><body><div class='ad'><div class='top'></div><div class='shade'></div><div class='brand'>TAG</div><div class='bs'>TARIQ ALUMINUM &amp; GLASS</div>
<h1>{h1} <span>{h2}</span></h1><div class='sub'>{sub}</div><div class='cta'>Call 0321 4001777</div><div class='addr'>Ghazi Road, Lahore</div></div></body></html>"""
hp=pathlib.Path(out).with_suffix(".html"); hp.write_text(html)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1350}); await pg.goto("file://"+str(hp.resolve())); await pg.wait_for_timeout(400)
        await pg.screenshot(path=out); await b.close()
asyncio.run(main())
