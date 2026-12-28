"""Som da versão 4: voz na frente, samba cedendo a ela, cada efeito no movimento. uso: OPCV_PROJETO=… SONS_REAIS=… som.py <projeto> <mudo.mp4> <saida.mp4>"""
import os, sys, json, subprocess, numpy as np
from pathlib import Path
O=Path(os.environ["OPCV_PROJETO"]).expanduser(); P,VI,OUT=map(Path,sys.argv[1:4]); FF=str(Path.home()/".local/bin/ffmpeg"); SR=48000
B=Path(os.environ["SONS_REAIS"]).expanduser()
E=json.loads((P/"eventos4.json").read_text()); N=int(E["dur"]*SR)
def le(p,af=None): return np.frombuffer(subprocess.run([FF,"-v","error","-i",str(p)]+(["-af",af] if af else [])+["-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
cache={}
def arq(n):
    if n not in cache: cache[n]=le(next(p for p in(B/f"{n}.mp3",O/f"audio/{n}.mp3") if p.exists()))
    return cache[n]
fx=np.zeros((N+3*SR,2)); us=[]
def bota(t,n,i,d,db,tom=1.):
    a=arq(n)[int(i*SR):int((i+d)*SR)]; x=np.linspace(0,len(a)-1,int(len(a)/tom)); a=np.stack([np.interp(x,np.arange(len(a)),a[:,c]) for c in(0,1)],1); a=a/abs(a).max()*10**((db+5)/20)
    e=min(150,len(a)//4); s=min(2800,len(a)//3); a[:e]*=np.linspace(0,1,e)[:,None]; a[-s:]*=np.linspace(1,0,s)[:,None]; k=max(0,int(t*SR)); a=a[:len(fx)-k]; fx[k:k+len(a)]+=a; us.append((round(t,2),n))
L=dict(papel=([("papel-2380",.17,.6),("papel-1105",.11,.56),("papel-2384",.02,.28),("papel-2379",.97,.45),("papel-1104",.11,.2)],-15),pena=([("pena-2367",.03,.45),("pena-2369",.02,.45),("pena-2376",.3,.45)],-13),foto=([("foto-1438",.07,.3),("foto-386",.13,.24),("foto-1440",.15,.4)],-14),fita=([("fita-3102",1.4,.3),("fita-3102",1.72,.3)],-17),chave=([("chave-2839",0,.4)],-14),brinde=([("brinde-2836",0,.8),("brinde-154",0,.8)],-15))
TIPO=[("tipo-1382",.135,.1),("tipo-1369",.115,.1),("tipo-1365",.15,.1),("tipo-1384",.125,.1),("tipo-1367",.125,.12)]; c={}
for q,t in E["ev"]:
    if q=="nada": continue
    if q=="tit":
        for j in range(4): bota(t+j*.08,*TIPO[j],-20,1+.02*j)
        continue
    l,db=L[q]; k=c.get(q,0); c[q]=k+1; bota(t,*l[k%len(l)],db,1+.04*((k//len(l))%4)*(-1)**k)
for t,n,i,d,db in E["sons"]: bota(t,n,i,d,db)
for t,i,d,db in((12.7,2,4.4,-25),(28.9,5,3.7,-21),(32.5,9,2.3,-17)): bota(t,"bar-360",i,d,db)   # vozerio de bar de verdade
v=np.zeros((N,2)); a=le(O/"audio/VOZ.wav"); k=int(E["voz"]*SR); v[k:k+len(a)]=a[:N-k]
m=le(O/"audio/trilha-bruno1.mp3","loudnorm=I=-17:TP=-2")[int(10.681*SR):][:N]; m[-int(1.3*SR):]*=np.linspace(1,0,int(1.3*SR))[:,None]
env=np.convolve(abs(v).max(1),np.ones(9600)/9600,"same"); g=1-.62*np.clip(env/.05,0,1); m=m*g[:,None]   # a trilha cede à voz
mix=v+m+fx[:N]; r=lambda x:20*np.log10(np.sqrt((x[k:k+len(a)]**2).mean())+1e-9); print("na fala: voz %.1f, trilha %.1f, efeitos %.1f dB"%(r(v),r(m),r(fx[:N])),"|",len(us),"efeitos")
w=OUT.with_suffix(".f32"); mix.astype(np.float32).tofile(w)
subprocess.run([FF,"-y","-v","error","-i",str(VI),"-f","f32le","-ar",str(SR),"-ac","2","-i",str(w),"-af","loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000","-map","0:v","-map","1:a","-c:v","libx264","-crf","20","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",str(OUT)],check=True); w.unlink()
