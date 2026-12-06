import glob,sys
from PIL import Image,ImageDraw
pat=sys.argv[1]; out=sys.argv[2]; box=tuple(int(x) for x in sys.argv[3].split(',')) if len(sys.argv)>3 else (330,150,630,500)
fs=sorted(glob.glob('/home/user/nier/run/preview/'+pat))
cw,ch=box[2]-box[0],box[3]-box[1]; sc=1.0
cols=4;W=cw;H=ch+14
for k in range(0,len(fs),8):
    c=fs[k:k+8];rows=(len(c)+cols-1)//cols;S=Image.new('RGB',(W*cols,H*rows),(30,30,30));d=ImageDraw.Draw(S)
    for i,f in enumerate(c):
        S.paste(Image.open(f).convert('RGB').crop(box),((i%cols)*W,(i//cols)*H));d.text(((i%cols)*W+3,(i//cols)*H+ch),f.split('/')[-1][:-4],fill=(255,255,0))
    S.save(f'{out}{k//8}.png')
