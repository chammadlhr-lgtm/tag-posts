import asyncio, pathlib, re
src = pathlib.Path(__file__).with_name("make_posters.py").read_text()
head = src.split("posters = {}")[0].replace('OUT = pathlib.Path("/home/claude/tag/out")','OUT = pathlib.Path(__file__).parent / "posters"')
exec(head)
html = page(
    "linear-gradient(160deg,#10231c 0%,#143329 55%,#1c4a3a 100%)", "#f2b84b",
    ".r1{position:absolute;right:90px;top:230px;width:230px;height:340px;border:10px solid #8f9bad;border-radius:6px;background:linear-gradient(135deg,rgba(255,255,255,.2),rgba(120,200,170,.08))}"
    ".r2{position:absolute;right:250px;top:260px;width:230px;height:340px;border:10px solid #c9d1dc;border-radius:6px;background:linear-gradient(135deg,rgba(255,255,255,.25),rgba(120,200,170,.1))}",
    HEAD + "<div class='r1' style='width:150px;right:60px'></div><div class='r2' style='width:150px;right:240px'></div><div class='r2' style='width:150px;right:420px'></div><div class='copy' style='top:660px'><h1>Glass<br><span>Railings</span></h1><p>Clear glass for stairs, balconies and terraces. Tell us your size.</p></div>" + FOOT)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        await pg.set_content(html); await pg.wait_for_timeout(300)
        await pg.screenshot(path=str(OUT/"08_glass_railings.jpg"), type="jpeg", quality=92)
        await b.close()
asyncio.run(main())
