from PIL import Image
import numpy as np, sys
D="/tmp/daldri-fix"
def srgb2lin(c): return np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4)
def lin2srgb(c): return np.where(c<=0.0031308,c*12.92,1.055*np.clip(c,0,1)**(1/2.4)-0.055)
face=Image.open(f"{D}/src_Daldri_Face.002.png").convert('RGB').resize((1024,1024),Image.LANCZOS)
face.save(f"{D}/bake_face.png"); print("face",face.size)
sock=np.asarray(Image.open(f"{D}/src_Hyouga_socks.png").convert('RGB')).astype(np.float32)/255
lum=srgb2lin(sock) @ np.array([0.2126,0.7152,0.0722],dtype=np.float32)
lo=np.array([0.6354,0.4024,0.6313],dtype=np.float32); hi=np.ones(3,dtype=np.float32)
out=lo[None,None,:]*(1-lum[...,None])+hi[None,None,:]*lum[...,None]
Image.fromarray((lin2srgb(out)*255).astype(np.uint8)).save(f"{D}/bake_stockings.png"); print("stockings done")
axis=sys.argv[1] if len(sys.argv)>1 else 'v'
S=512; t=np.linspace(0,1,S,dtype=np.float32)
fac=np.clip((t-0.355)/(1-0.355),0,1)
c0=np.array([1.0,0.7758,0.9647],dtype=np.float32); c1=np.array([0.5587,0.0623,0.2072],dtype=np.float32)
grad=c0[None,:]*(1-fac[:,None])+c1[None,:]*fac[:,None]
img=np.repeat(grad[:,None,:],S,axis=1)
if axis=='u': img=np.transpose(img,(1,0,2))
if axis=='v': img=img[::-1]
Image.fromarray((lin2srgb(img)*255).astype(np.uint8)).save(f"{D}/bake_hair.png"); print("hair axis",axis)
