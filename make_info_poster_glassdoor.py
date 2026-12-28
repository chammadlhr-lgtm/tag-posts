import asyncio, pathlib
from PIL import Image
from playwright.async_api import async_playwright
src=open("/home/claude/tag-posts/make_info_posters2.py").read().split("P={}")[0]
exec(src.replace("import asyncio, pathlib","").replace("from PIL import Image","").replace("from playwright.async_api import async_playwright",""))
P={}
P["info_09_glass_doors"]=(HEAD+"<div class='kick'>GLASS DOORS</div><h1>Glass door <span>checklist</span></h1><div class='rule' style='top:412px'></div>"
 +"<div class='chk' style='top:480px'>"
 "<div><span>1</span><p style='margin:0'>Width and height of the opening<small>Measure the opening, in one unit</small></p></div>"
 "<div><span>2</span><p style='margin:0'>Swing, sliding or pivot<small>Tell us how you want it to open</small></p></div>"
 "<div><span>3</span><p style='margin:0'>Clear, tinted or frosted glass<small>We can supply every type of glass</small></p></div>"
 "<div><span>4</span><p style='margin:0'>Frame colour and finish<small>Black, brass or another finish: tell us the look</small></p></div>"
 "</div>"+FOOT)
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
