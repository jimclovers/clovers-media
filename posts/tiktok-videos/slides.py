import sys, subprocess, os
from PIL import Image, ImageFilter, ImageEnhance
# usage: slides.py out.mp4 secs img1 img2 ...
out=sys.argv[1]; secs=float(sys.argv[2]); imgs=sys.argv[3:]
d=os.path.dirname(out); fr=[]
for i,p in enumerate(imgs):
    im=Image.open(p).convert('RGB')
    if im.size!=(1080,1920):
        im.thumbnail((1080,1920))
        bg=im.resize((1080,1920)).filter(ImageFilter.GaussianBlur(40)); bg=ImageEnhance.Brightness(bg).enhance(0.75)
        bg.paste(im,((1080-im.width)//2,(1920-im.height)//2)); im=bg
    f=f'{d}/_f{i}.jpg'; im.save(f,quality=92); fr.append(f)
n=len(fr); T=0.6
durs=[secs+ (1.0 if i==0 else 0) for i in range(n)]
total=sum(durs)-T*(n-1)
cmd=['ffmpeg','-y','-loglevel','error']
for f,t in zip(fr,durs): cmd+=['-loop','1','-t',str(t),'-framerate','30','-i',f]
cmd+=['-i','/tmp/hr/music.mp3']
fc=''.join(f'[{i}:v]format=yuv420p,setsar=1[v{i}];' for i in range(n))
prev='v0'; off=0
for i in range(1,n):
    off+=durs[i-1]-T
    fc+=f'[{prev}][v{i}]xfade=transition=slideleft:duration={T}:offset={off:.2f}[x{i}];'; prev=f'x{i}'
fc+=f'[{n}:a]atrim=0:{total},afade=t=in:d=0.5,afade=t=out:st={total-2}:d=2,volume=0.6,loudnorm=I=-18[au]'
cmd+=['-filter_complex',fc,'-map',f'[{prev}]','-map','[au]','-c:v','libx264','-crf','20','-preset','medium','-c:a','aac','-b:a','160k','-r','30','-movflags','+faststart','-t',f'{total:.2f}',out]
subprocess.run(cmd,check=True); print(out,round(total,1))
