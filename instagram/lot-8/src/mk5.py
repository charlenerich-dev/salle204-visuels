import sys,wave,subprocess,math
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
from txt import VID
k=sys.argv[1]; prev=len(sys.argv)>2
f,_,L=VID[k]; BG=(255,224,138) if f=='q' else (255,243,220); FPS=30;SR=48000
base=Image.new('RGB',(1080,1920),BG); b=Image.open(f'lay/{k}_b.png').convert('RGBA'); base.paste(b,(0,0),b)
def sub(n,hmax,wmax):
    im=Image.open(f'n/{dict(mot="mot2").get(n,n)}.png').convert('RGB'); a=np.asarray(im).astype(int)
    m=np.median(a[:60].reshape(-1,3),0); 
    pass
    df=np.abs(a-m).max(2); al=np.clip((df-10)/22,0,1)
    mk=Image.fromarray((df>40).astype('uint8')*255); mk=mk.filter(ImageFilter.MinFilter(3)); x0,y0,x1,y1=mk.getbbox()
    # garde l'intérieur du sujet (crème sur crème) : fond gardé, fondu sur les bords
    p=26; box=(max(0,x0-p),max(0,y0-p),min(im.width,x1+p),min(im.height,y1+p)); a=np.clip(a+np.array(BG)-m,0,255)
    lo=(df<=10); a[lo]=BG
    im=Image.fromarray(a.astype('uint8')).crop(box); z=min(hmax/im.height,wmax/im.width); return im.resize((int(im.width*z),int(im.height*z)),Image.LANCZOS)
V=[]
for i in range(len(L)):
    w=wave.open(f'v/{k}{i}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; V.append(np.interp(np.arange(len(x)*2)/2,np.arange(len(x)),x))
tot=sum(len(v) for v in V)/SR; g=min(.8,(28.7-tot-(3 if f=='q' else 0))/len(L)); lead=g*.3
cards=[];t=0
for i,v in enumerate(V):
    D=len(v)/SR+g+(3 if (f=='q' and i==0) else 0)+(.9 if i==len(V)-1 else 0); cards.append((t,D)); t+=D
N=int(t*FPS); A=np.zeros(int(t*SR)+SR//5)
def add(x,at): s=int(at*SR); A[s:s+len(x)]+=x[:len(A)-s]
def pop(fr,d,v): n=np.arange(int(d*SR))/SR; return v*np.sin(2*np.pi*fr*n)*np.exp(-n*28)*np.minimum(1,n*400)
IM=[]
for i,(cl,h,n) in enumerate(L):
    ly=Image.open(f'lay/{k}_{i}.png').convert('RGBA').crop((0,430,1080,1450)); s=None
    if n:
        bot=Image.fromarray((np.asarray(ly)[:,:,3]>40).astype('uint8')*255).getbbox()[3]+430
        s=sub(n,min(1395-bot-30,620),800)
    IM.append((ly,s)); add(V[i],cards[i][0]+lead)
    if i: add(pop(520,.18,.10),cards[i][0])
if f=='q':
    q=cards[0][0]+cards[0][1]-3
    for j in range(3): add(pop(880,.15,.13),q+j)
    add(pop(1175,.35,.14),q+3)
dg=[Image.open(f'lay/d{n}.png').convert('RGBA') for n in '321'] if f=='q' else []
def frame(T):
    i=max(j for j,c in enumerate(cards) if c[0]<=T+1e-6); u=T-cards[i][0]; ly,s=IM[i]; im=base.copy()
    e=1 if i==0 else min(1,u/.32); e=1-(1-e)**3
    if s is not None:
        dy=int((1-e)*90+7*math.sin(u*3.2)) ; dx=int(3*math.sin(u*1.7)); im.paste(s,((1080-s.width)//2+dx+(60 if s.width<700 else 0),1405-s.height+dy-6)); im.paste(base.crop((0,1400,1080,1920)),(0,1400)) if dy>4 else None
        ub=b.crop((0,1400,320,1470)); im.paste(ub,(0,1400),ub)
        bb=b.crop((0,1465,1080,1920)); im.paste(bb,(0,1465),bb)
    if e<1: ly=ly.copy(); ly.putalpha(ly.getchannel('A').point(lambda p:int(p*e)))
    im.paste(ly,(0,430+int((1-e)*50)),ly)
    if f=='q' and i==0:
        r=cards[0][1]-u
        if r<3: im.paste(dg[min(2,int(3-r))],(0,0),dg[min(2,int(3-r))]); ImageDraw.Draw(im).rectangle((296,1445,296+int(784*r/3),1464),fill=(217,67,47))
    return im,(i,e>=1 and s is None and not(f=='q' and i==0 and cards[0][1]-u<3))
if prev:
    fr=[frame(c[0]+(c[1]-1.5 if (f=='q' and j==0) else .7))[0].crop((0,240,1080,1680)).resize((270,360)) for j,c in enumerate(cards)]
    o=Image.new('RGB',(276*len(fr),360),'white'); [o.paste(x,(276*j,0)) for j,x in enumerate(fr)]; o.save(f'out/{k}_p.jpg',quality=82); frame(0)[0].save(f'out/{k}_c.jpg',quality=90); print(k,round(t,1),round(g,2)); sys.exit()
A=(np.clip(A,-1,1)*32767).astype('<i2'); w=wave.open(f'out/{k}.wav','wb'); w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(A.tobytes());w.close()
p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i out/{k}.wav -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart out/{k}.mp4'.split(),stdin=subprocess.PIPE)
last=None
for n in range(N):
    T=n/FPS; i=max(j for j,c in enumerate(cards) if c[0]<=T+1e-6)
    if last and last[0]==i and last[1] and not(f=='q' and i==0 and cards[0][1]-T<=3.05): p.stdin.write(buf); continue
    im,last=frame(T); buf=im.tobytes(); p.stdin.write(buf)
p.stdin.close(); p.wait(); print(k,round(t,1))
