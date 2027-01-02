import sys,wave,subprocess,json,glob
import numpy as np
SR=48000
def rd(f):
    w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768;r=w.getframerate();x=x if w.getnchannels()==1 else x.reshape(-1,w.getnchannels()).mean(1);return np.interp(np.arange(int(len(x)*SR/r))*r/SR,np.arange(len(x)),x)
def put(A,x,t,v=1): s=int(t*SR); x=x[:max(0,len(A)-s)]; A[s:s+len(x)]+=x*v
def note(fr,d=.5,v=.05):  # petite note de bois, douce
    n=np.arange(int(d*SR))/SR; return v*(np.sin(2*np.pi*fr*n)+.25*np.sin(2*np.pi*fr*4*n)*np.exp(-n*30))*np.exp(-n*9)*np.minimum(1,n*150)
def paper(d=.45):
    n=int(d*SR); r=np.random.RandomState(5).randn(n); f=np.convolve(r,np.ones(40)/40,'same')-np.convolve(r,np.ones(200)/200,'same'); return f*np.sin(np.pi*np.arange(n)/n)**2*.25
def thud():
    n=np.arange(int(.25*SR))/SR; return .35*np.sin(2*np.pi*(95-60*n)*n)*np.exp(-n*22)*np.minimum(1,n*300)
def bed(A,EV,mus,lvl=.045):
    m=rd(mus); m=m[int(.05*SR):]; L=len(A)
    if len(m)<L: m=np.concatenate([m,np.zeros(L-len(m))])
    m=m[:L]; m=m/np.sqrt((m**2).mean())*lvl; g=np.ones(L)
    for a,z in EV: g[max(0,int(a*SR)):int(z*SR)]=.6
    g=np.convolve(np.pad(g,(SR//4,SR//4),mode='edge'),np.ones(SR//2)/(SR//2),'same')[SR//4:SR//4+L]
    t=np.arange(L)/SR; A+=m*g*np.minimum(1,t/.6)*np.minimum(1,(t[-1]-t)/1.5)
def save(A,k,src):
    w=wave.open(f'{k}.new.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(A,-1,1)*32767).astype('<i2').tobytes());w.close()
    subprocess.run(f'ffmpeg -y -v error -i {src} -i {k}.new.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-16:TP=-2:LRA=9 -c:a aac -b:a 160k -ar 48000 -movflags +faststart {k}_n.mp4'.split(),check=True)
def length(f): return float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',f]).decode().strip().strip(','))
Q='tun moi rdu poi vac'.split()
def quiz(k):
    q=k in Q; V=[rd(f'{k}{i}.wav') for i in range(3 if q else 6)]
    # mk5 : même calcul du minutage
    tot=sum(map(len,V))/SR; g=min(.8,(28.7-tot-(3 if q else 0))/len(V)); cards=[];t=0
    for i,v in enumerate(V):
        D=len(v)/SR+g+(3 if q and i==0 else 0)+(.9 if i==len(V)-1 else 0); cards.append((t,D)); t+=D
    A=np.zeros(int(t*SR)+SR//5); EV=[]
    for i,v in enumerate(V):
        a=cards[i][0]+g*.3; put(A,v,a); EV.append((a,a+len(v)/SR))
        if i: put(A,note(392),cards[i][0])
    if q:
        z=cards[0][0]+cards[0][1]-3
        for j in range(3): put(A,note([330,330,330][j],.5,.04),z+j)
        put(A,note(523,.8,.05),z+3)
    print(k,round(t,2),length(k+'.mp4')); A=A[:int(length(k+'.mp4')*SR)]; bed(A,EV,'A.wav'); save(A,k,k+'.mp4')
def pj():
    P=[(4,[("pj0",.6)]),(6,[("pj1",.4),("pj2",3.9)]),(4,[("pj3",.6),("pj4",2.0)]),(5,[("pj5",1.1)]),(4,[("pj6",.9)]),(5,[("pj7",.8)])]; V=1.1;SEG=[]
    for i,(D,L) in enumerate(P):
        g=[];last=i==5
        g.append((0,L[0][1],1.) if i==0 else (0,L[0][1],1.9) if i==3 else (max(0,L[0][1]-.3),L[0][1],1.))
        for j,(n,t) in enumerate(L):
            e=t+len(rd(n+'.wav'))/SR; nx=L[j+1][1] if j+1<len(L) else None
            if nx:
                e=min(e,nx); g.append((t,e,V))
                if nx>e: g.append((e,nx,max(1.,(nx-e)/.28)))
            else:
                e=min(e,D); g.append((t,e,V)); r=D-e
                if last: g.append((e,D,max(.8,min(1.4,r/2.1))))
                elif r>0: g.append((e,min(D,e+.4),1.25))
        SEG.append(g)
    def c2o(g,c):
        t=0
        for a,b,v in g:
            if c<=b: return t+max(0,c-a)/v
            t+=(b-a)/v
        return t
    NF=[round(sum((b-a)/v for a,b,v in g)*30) for g in SEG]; tot=.6+sum(NF)/30; A=np.zeros(int(tot*SR)+10); t0=.6; EV=[]
    for i,(D,L) in enumerate(P):
        if i: put(A,paper(),t0-.04)
        for n,t in L:
            subprocess.run(['ffmpeg','-y','-v','error','-i',n+'.wav','-af','atempo=1.1',n+'.f.wav'],check=True); x=rd(n+'.f.wav'); q=t0+c2o(SEG[i],t); put(A,x,q); EV.append((q,q+len(x)/SR))
        if i==3: put(A,thud(),t0+.05)
        t0+=NF[i]/30
    print('pj',round(tot,2),length('pj.mp4')); bed(A,EV,'B.wav'); save(A,'pj','pj.mp4')
if __name__=='__main__':
    for k in sys.argv[1:]: pj() if k=='pj' else quiz(k)
