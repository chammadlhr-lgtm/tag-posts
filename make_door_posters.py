import asyncio, pathlib
from PIL import Image, ImageOps
from playwright.async_api import async_playwright
U="/mnt/user-data/uploads/"
SRC=pathlib.Path("/home/claude/tag/doorsrc"); OUT=pathlib.Path("/home/claude/tag/out")
# name, file, focus_x, focus_y (0-1 centre of crop), zoom, tag, h1, h2(gold), sub
J=[
 ("door_01_grey","ca3b99e6-image.jpg",0.52,0.45,1.0,"ALUMINIUM STRUCTURE DOOR","Doors that","make an entrance","Dekton sheet finish. Custom sizes available."),
 ("door_02_grey_wide","08694664-image.jpg",0.52,0.40,1.0,"MADE BY TAG","Built to your","opening size","Aluminium structure doors. Custom sizes available."),
 ("door_03_cream","b309727a-image.jpg",0.48,0.45,1.0,"ALUMINIUM STRUCTURE DOOR","Make a grand","first impression","Dekton sheet finish. Custom sizes available."),
 ("door_04_tall","acd66e24-image.jpg",0.50,0.45,1.0,"FLOOR-TO-CEILING DOORS","Tall doors,","made to measure","Aluminium structure doors. Custom sizes available."),
 ("door_05_owner","6196324a-image.jpg",0.50,0.40,1.0,"ALUMINIUM STRUCTURE DOORS","Grand entrances,","lasting impressions","Aluminium structure doors. Custom sizes available."),
]
def prep(name,f,fx,fy,z):
    im=ImageOps.exif_transpose(Image.open(U+f)).convert("RGB")
    W,H=im.size; tw,th=1080,1350
    s=max(tw/W,th/H)*z
    im=im.resize((int(W*s),int(H*s)),Image.LANCZOS)
    W,H=im.size
    x=int(min(max(fx*W-tw/2,0),W-tw)); y=int(min(max(fy*H-th/2,0),H-th))
    im.crop((x,y,x+tw,y+th)).save(SRC/f"{name}.jpg",quality=92)
HTML="""<html><head><meta charset='utf-8'><style>
html,body{margin:0;width:1080px;height:1350px;overflow:hidden}
.ad{position:relative;width:1080px;height:1350px;font-family:Inter,'Noto Sans','DejaVu Sans',Arial,sans-serif;color:#fff;background:url(file://%(bg)s) center/cover}
.shade{position:absolute;left:0;right:0;bottom:0;height:600px;background:linear-gradient(to top,rgba(8,12,22,.97) 0%%,rgba(8,12,22,.92) 55%%,rgba(8,12,22,0) 100%%)}
.top{position:absolute;left:0;top:0;right:0;height:230px;background:linear-gradient(to bottom,rgba(8,12,22,.8),rgba(8,12,22,0))}
.brand{position:absolute;left:64px;top:50px;font-size:72px;font-weight:900;letter-spacing:8px;color:#e8b84b}
.bs{position:absolute;left:66px;top:132px;font-size:24px;font-weight:600;letter-spacing:3px;color:#e6e9ef}
.tag{position:absolute;left:64px;top:878px;text-shadow:0 2px 8px #000;font-size:28px;font-weight:700;letter-spacing:4px;color:#e8b84b}
h1{position:absolute;left:64px;top:918px;margin:0;font-size:78px;line-height:1.04;font-weight:900;width:960px}
h1 span{color:#e8b84b}
.sub{position:absolute;left:64px;top:1096px;font-size:30px;font-weight:500;color:#dfe5ee}
.cta{position:absolute;left:64px;bottom:56px;padding:20px 42px;border-radius:999px;background:#e8b84b;color:#111;font-size:40px;font-weight:900}
.addr{position:absolute;right:64px;bottom:76px;font-size:30px;font-weight:600;color:#dfe5ee}
</style></head><body><div class='ad'><div class='top'></div><div class='shade'></div>
<div class='brand'>TAG</div><div class='bs'>TARIQ ALUMINUM &amp; GLASS</div>
<div class='tag'>%(tag)s</div><h1>%(h1)s<br><span>%(h2)s</span></h1><div class='sub'>%(sub)s</div>
<div class='cta'>Call 0321 4001777</div><div class='addr'>Ghazi Road, Lahore</div></div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for name,f,fx,fy,z,tag,h1,h2,sub in J:
            prep(name,f,fx,fy,z)
            html=HTML%dict(bg=str(SRC/f"{name}.jpg"),tag=tag,h1=h1,h2=h2,sub=sub)
            hp=SRC/f"{name}.html"; hp.write_text(html)
            await pg.goto("file://"+str(hp)); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(OUT/f"{name}.png")); print(name)
        await b.close()
asyncio.run(main())
