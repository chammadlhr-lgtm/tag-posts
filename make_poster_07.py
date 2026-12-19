import asyncio, pathlib, re
src = pathlib.Path(__file__).with_name("make_posters.py").read_text()
head = src.split("posters = {}")[0].replace('OUT = pathlib.Path("/home/claude/tag/out")','OUT = pathlib.Path(__file__).parent / "posters"')
exec(head)
html = page(
    "linear-gradient(160deg,#10231c 0%,#143329 55%,#1c4a3a 100%)", "#f2b84b",
    ".r1{position:absolute;right:90px;top:230px;width:230px;height:340px;border:10px solid #8f9bad;border-radius:6px;background:linear-gradient(135deg,rgba(255,255,255,.2),rgba(120,200,170,.08))}"
    ".r2{position:absolute;right:250px;top:260px;width:230px;height:340px;border:10px solid #c9d1dc;border-radius:6px;background:linear-gradient(135deg,rgba(255,255,255,.25),rgba(120,200,170,.1))}",
    HEAD + "<div class='r1'></div><div class='r2'></div><div class='copy' style='top:660px'><h1>Sliding<br><span>Doors</span></h1><p>Aluminium and glass, made to your size</p></div>" + FOOT)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        await pg.set_content(html); await pg.wait_for_timeout(300)
        await pg.screenshot(path=str(OUT/"07_sliding_doors.jpg"), type="jpeg", quality=92)
        await b.close()
asyncio.run(main())
