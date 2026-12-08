import sys,glob,os
from PIL import Image, ImageDraw
d=sys.argv[1]; out=sys.argv[2]; box=tuple(int(x) for x in sys.argv[3].split(',')) if len(sys.argv)>3 else (0,0,1280,800)
fs=sorted(glob.glob(os.path.join(d,'captures','*.jpg')))
ims=[]
for f in fs:
    im=Image.open(f).crop(box); dr=ImageDraw.Draw(im); dr.rectangle([0,0,300,14],fill=(255,255,0)); dr.text((2,1),os.path.basename(f),fill=(0,0,0)); ims.append(im)
w,h=ims[0].size; cols=2; rows=(len(ims)+1)//2
M=Image.new('RGB',(w*cols,h*rows),'white')
for i,im in enumerate(ims): M.paste(im,((i%cols)*w,(i//cols)*h))
M.save(out)
print(len(ims),M.size)
