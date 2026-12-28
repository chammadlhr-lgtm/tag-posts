import asyncio, pathlib
from PIL import Image
from playwright.async_api import async_playwright
src=open("/home/claude/tag-posts/make_info_posters2.py").read().split("P={}")[0]
exec(src.replace("import asyncio, pathlib","").replace("from PIL import Image","").replace("from playwright.async_api import async_playwright",""))
P={}
P["info_10_measuring_mistakes"]=(HEAD+"<div class='kick'>MEASURING TIPS</div><h1>4 window measuring <span>mistakes</span></h1><div class='rule' style='top:412px'></div>"
 +"<div class='chk' style='top:480px'>"
 "<div><span>1</span><p style='margin:0'>Measuring the old window<small>Measure the opening in the wall instead</small></p></div>"
 "<div><span>2</span><p style='margin:0'>Mixing units<small>Pick feet, inches or mm and stay with one</small></p></div>"
 "<div><span>3</span><p style='margin:0'>Not saying how it opens<small>Sliding, openable or fixed: tell us</small></p></div>"
 "<div><span>4</span><p style='margin:0'>Sending only one number<small>Send width x height, and a photo helps</small></p></div>"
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
