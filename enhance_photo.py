import sys, numpy as np
from PIL import Image, ImageEnhance, ImageFilter
# usage: enhance_photo.py in.jpg out.jpg  -- grades only the photo area (y 150..1090), leaves TAG logo and bottom panel untouched
src,out=sys.argv[1:3]
im=Image.open(src).convert("RGB"); W,H=im.size
y0,y1=int(H*0.11),int(H*0.80)
ph=im.crop((0,y0,W,y1))
a=np.asarray(ph).astype(np.float32)/255
a=np.clip((a-0.5)*1.12+0.5+0.02,0,1)                 # contrast
a[...,0]*=1.05; a[...,2]*=0.94                        # warm tone
g=a.mean(2,keepdims=True); a=np.clip(g+(a-g)*1.18,0,1) # saturation
h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w]
v=1-0.22*(((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2))**2)/2  # soft vignette
a=np.clip(a*v[...,None],0,1)
ph=Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2,60,3))
# feather blend into original at edges
mask=np.ones((y1-y0,W),np.float32); f=40
for i in range(f): mask[i]*=i/f; mask[-1-i]*=i/f
base=im.copy(); orig=np.asarray(im.crop((0,y0,W,y1))).astype(np.float32)
mix=orig*(1-mask[...,None])+np.asarray(ph).astype(np.float32)*mask[...,None]
base.paste(Image.fromarray(mix.astype(np.uint8)),(0,y0)); base.save(out,quality=93)
