import glob,sys
from PIL import Image,ImageDraw
pat=sys.argv[1]; out=sys.argv[2]
fs=sorted(glob.glob('/home/user/nier/run/preview/'+pat))
W,H=330,290
for k in range(0,len(fs),12):
    ch=fs[k:k+12];S=Image.new('RGB',(W*4,H*3),(30,30,30));d=ImageDraw.Draw(S)
    for i,f in enumerate(ch):
        im=Image.open(f).convert('RGB').crop((200,110,760,530)).resize((W-4,int((W-4)*420/560)))
        S.paste(im,((i%4)*W+2,(i//4)*H+2));d.text(((i%4)*W+6,(i//4)*H+H-16),f.split('/')[-1][:-4],fill=(255,255,0))
    S.save(f'{out}{k//12}.png')
