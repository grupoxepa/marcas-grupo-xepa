"""Vídeo 1 do OPCV, versão 4: colagem em camadas no tempo da narração. uso: OPCV_PROJETO=… OPCV_DRIVE=… cenas.py <projeto HyperFrames>"""
import os, sys, json, shutil, pathlib, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageFont, ImageDraw, ImageChops
from scipy import ndimage as nd
O=pathlib.Path(os.environ["OPCV_PROJETO"]).expanduser(); M=pathlib.Path(__file__).resolve().parents[1]; P=pathlib.Path(sys.argv[1]).expanduser(); A=P/"assets"; A.mkdir(parents=True,exist_ok=True); H=pathlib.Path.home()
D=pathlib.Path(os.environ["OPCV_DRIVE"]).expanduser(); K=M/"kv/elementos"; T=D/"MARCA/2026/CAMADAS-THOBIAS"; R=M/"ilustracoes"
MOD=str(D/"FONTS/modesto-condensed/modesto-condensed.otf"); STO=str(D/"FONTS/Story_Script/StoryScript-Regular.ttf")
VERM,AZUL,TEAL,CREME,AMAR,ESC=(234,65,54),(0,171,227),(55,135,147),(246,246,234),(250,214,64),(53,58,61)
shutil.copy(H/"RAIZ-STUDIO/projetos/xepa-proof-002/assets/gsap.min.js",A/"gsap.min.js"); V=.15; rng=np.random.default_rng(7); SZ={}
# --- fundos: cor chapada com o grão do Thobias
gr=Image.open(K/"textura-graos-multiply.jpg").convert("RGB").resize((1530,1920)).crop((225,0,1305,1920)); papel=Image.open(K/"papel-creme-opcv.jpg").convert("RGB").resize((1530,1920)).crop((225,0,1305,1920))
for n,c in dict(creme=None,verm=VERM,azul=AZUL,teal=TEAL,amar=AMAR).items(): (ImageChops.multiply(Image.new("RGB",(1080,1920),c),gr) if c else papel).save(A/f"f_{n}.jpg",quality=93)
def cola(im,n,borda=9,sombra=12):
    """papel recortado: borda creme e sombra dura"""
    m=borda+sombra+6; q=Image.new("RGBA",(im.width+2*m,im.height+2*m)); q.paste(im,(m,m)); al=q.getchannel("A")
    b=al.filter(ImageFilter.GaussianBlur(borda/2)).point(lambda v:min(255,v*7)) if borda else al
    o=Image.new("RGBA",q.size); s=Image.new("RGBA",q.size,ESC+(0,)); s.putalpha(ImageChops.offset(b,sombra,sombra).point(lambda v:int(v*.32))); o.alpha_composite(s)
    if borda: c=Image.new("RGBA",q.size,CREME+(0,)); c.putalpha(b); o.alpha_composite(c)
    o.alpha_composite(q); o.save(A/f"{n}.png"); SZ[n]=(o.width,o.height,m); return n
def mj(n,w,**k):
    im=Image.open(R/f"{n}.png").convert("RGBA"); return cola(im.resize((w,round(w*im.height/im.width)),Image.LANCZOS),f"{n}_{w}",**k)
def gente(n,w,corte=1.):
    """foto recortada em preto e branco quente; só cor e contraste, rosto e corpo intactos"""
    a=Image.open(O/f"rec/{n}.png").convert("RGBA"); a=a.crop((0,0,a.width,round(a.height*corte))); al=a.getchannel("A"); g=np.asarray(a.convert("L"),float)/255; op=np.asarray(al)>128
    lo,hi=np.percentile(g[op],(2,98)); g=np.clip((g-lo)/(hi-lo),0,1)**.8; e=np.array((38,30,30)); c=np.array((250,247,234)); im=Image.fromarray((e+(c-e)*g[...,None]).astype(np.uint8)).convert("RGBA"); im.putalpha(al)
    im=im.resize((w,round(w*a.height/a.width)),Image.LANCZOS); return cola(im,f"g_{n}_{w}",12,14)
def gasta(al,f=1.):
    """tinta de cartaz: borda irregular e falhas miúdas"""
    a=np.asarray(al,float)/255; h,w=a.shape; r=nd.gaussian_filter(rng.standard_normal((h,w)),1.1); r/=r.std(); g=nd.gaussian_filter(rng.standard_normal((h,w)),14); g/=g.std()
    b=np.clip((nd.gaussian_filter(a,1.3)+r*.085*f-.5)*4+.5,0,1); furo=np.clip((r*.8+g*.95-2.55)*3,0,1)*f; return Image.fromarray((b*(1-furo)*255).astype(np.uint8))
def txt(t,n,w,mx=300,cor=CREME,som=VERM,fonte=MOD):
    f=ImageFont.truetype(fonte,200); s=min(mx,200*w/f.getlength(t)); f=ImageFont.truetype(fonte,round(s)); x0,y0,x1,y1=f.getbbox(t); z=max(4,round(s*.035)) if som else 0; q=Image.new("L",(x1-x0+30+z,y1-y0+30+z)); ImageDraw.Draw(q).text((12-x0,12-y0),t,font=f,fill=255)
    al=gasta(q,1 if s>90 else .45); o=Image.new("RGBA",q.size)
    if som: c=Image.new("RGBA",q.size,som+(0,)); c.putalpha(ImageChops.offset(al,z,z)); o.alpha_composite(c)
    c=Image.new("RGBA",q.size,cor+(0,)); c.putalpha(al); o.alpha_composite(c); o.save(A/f"{n}.png"); SZ[n]=(o.width,o.height,12); return n
def placa(n,w,h,cor=VERM,arq="peças_05",linhas=(),cx=.86):
    """placa do Thobias esticada só no miolo, com o texto já impresso"""
    im=Image.open(T/f"{arq}.png").convert("RGBA"); e=.5; im=im.resize((round(im.width*e),round(im.height*e)),Image.LANCZOS); c=60; W,Hh=im.size; o=Image.new("RGBA",(w,h))
    xs,ys=((0,c),(c,W-c),(W-c,W)),((0,c),(c,Hh-c),(Hh-c,Hh)); xd,yd=((0,c),(c,w-c),(w-c,w)),((0,c),(c,h-c),(h-c,h))
    for i in range(3):
        for j in range(3): o.paste(im.crop((xs[i][0],ys[j][0],xs[i][1],ys[j][1])).resize((xd[i][1]-xd[i][0],yd[j][1]-yd[j][0])),(xd[i][0],yd[j][0]))
    c2=Image.new("RGBA",o.size,cor+(0,)); c2.putalpha(o.getchannel("A")); b=Image.new("RGBA",o.size,CREME+(0,)); b.putalpha(Image.eval(o.getchannel("A").filter(ImageFilter.MaxFilter(15)),lambda v:v)); b.alpha_composite(c2)
    ims=[]
    for k,(t,mx,ct,cs) in enumerate(linhas): txt(t,"_tmp",w*cx,mx,ct,cs); ims.append(Image.open(A/"_tmp.png"))
    if ims:
        g=-6; tot=sum(i.height for i in ims)+g*(len(ims)-1); y=(h-tot)//2+2
        for i in ims: b.alpha_composite(i,((w-i.width)//2,max(0,y))); y+=i.height+g
        (A/"_tmp.png").unlink()
    return cola(b,n,0,12)
# --- fachadas, sobre papel; a fechada tem a porta vazada
ff=Image.open(M/"ilustracoes/fachada/fachada-fechada-kv.png").convert("RGBA"); fa=Image.open(M/"ilustracoes/fachada/fachada-aberta-logo.png").convert("RGBA"); FE=.6; PORTA=[(324,470),(1492,482),(1492,1720),(324,1776)]
def fora(im):
    a=np.asarray(im)[...,:3].astype(int); cr=(abs(a-np.array(CREME)).sum(-1)<60); lim=np.zeros_like(cr); topo=nd.binary_erosion(cr,iterations=3); lab,_=nd.label(topo); ok=np.unique(np.r_[lab[2,:],lab[:330,2]]); chao=cr.copy(); chao[:1800]=False; return nd.binary_dilation(np.isin(lab,ok[ok>0]),iterations=4)&cr|chao
def fach(im,n,furo):
    al=np.where(fora(im),0,255).astype(np.uint8); m=Image.fromarray(al)
    if furo: ImageDraw.Draw(m).polygon(PORTA,fill=0)
    im=im.copy(); im.putalpha(m); im=im.resize((round(1968*FE),round(2464*FE)),Image.LANCZOS); g=gr.resize(im.size).point(lambda v:min(255,int(v*1.06))); c=ImageChops.multiply(im.convert("RGB"),g); c.putalpha(im.getchannel("A")); c.save(A/f"{n}.png")
fach(ff,"fachada",True); fach(ImageChops.offset(fa,18,15),"aberta",False)
m=Image.new("L",ff.size); ImageDraw.Draw(m).polygon(PORTA,fill=255); x0,y0,x1,y1=324,470,1492,1776; p=ff.copy(); p.putalpha(m); p.crop((x0,y0,x1,y1)).resize((round((x1-x0)*FE),round((y1-y0)*FE)),Image.LANCZOS).save(A/"porta.png"); PX,PY,PW,PH=x0*FE,y0*FE,(x1-x0)*FE,(y1-y0)*FE
for n,c in dict(verm=VERM,azul=AZUL,creme=CREME,teal=TEAL).items():
    b=Image.open(T/"peças_13.png").convert("RGBA").resize((1700,2300)); q=Image.new("RGBA",b.size,c+(0,)); q.putalpha(b.getchannel("A")); q.save(A/f"pincel_{n}.png")
lg=Image.open(O/"logo/opcv-atual.png").convert("RGBA"); lg.resize((760,round(760*lg.height/lg.width)),Image.LANCZOS).save(A/"logo.png"); SZ["logo"]=(760,round(760*lg.height/lg.width),0)
FFM=str(H/".local/bin/ffmpeg")
def clipe(n,ini,dur,sai): subprocess.run([FFM,"-y","-v","error","-ss",str(ini),"-t",str(dur),"-i",str(O/"abertura-1080.mp4"),"-vf",f"setpts=PTS*{sai/dur},fps=30,scale=1080:1920","-t",f"{sai+.1}","-an","-c:v","libx264","-crf","16","-g","15","-pix_fmt","yuv420p",str(A/f"{n}.mp4")],check=True)
# --- palco
js=[]; EV=[]; SONS=[]; html=[]; idn=[0]
ev=lambda q,t:EV.append([q,round(t,3)])
class Cena:
    def __init__(s,k,a,b,fundo,z,cam=.16): s.k,s.a,s.b,s.z,s.cam=k,a,b,z,cam; s.h=[f'<div class="bg" style="background-image:url(assets/f_{fundo}.jpg)"></div>'] if fundo else []
    def el(s,n,x,y,z,t=None,ent="pop",rot=0,som=None,bal=1.2,raw=None,sai=None):
        """x,y = canto do desenho, sem a sombra. z = profundidade: maior avança mais"""
        idn[0]+=1; i=f"e{idn[0]}"
        if raw is None: w,h,m=SZ[n]; raw=f'<img src="assets/{n}.png" alt="">'; x,y=x-m,y-m
        else: w,h=raw[1:]; raw=raw[0]
        s.h.append(f'<div class="ly" id="{i}c" data-layout-allow-overflow data-layout-allow-overlap><div class="id" id="{i}b" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="in" id="{i}">{raw}</div></div></div>')
        d=s.b-s.a; js.append(f'tl.fromTo("#{i}c",{{scale:1}},{{scale:{1+s.cam*z:.3f},duration:{d:.3f},ease:"none"}},{s.a:.3f});')
        if bal: js.append(f'tl.fromTo("#{i}b",{{rotation:{-bal*.5}}},{{rotation:{bal*.5},duration:{d:.3f},ease:"sine.inOut"}},{s.a:.3f});')
        if t is None: js.append(f'tl.set("#{i}",{{rotation:{rot}}},0);')
        else:
            t+=V; fr,to=dict(pop=("scale:0,rotation:%s"%(rot-25),"scale:1,duration:.24,ease:'back.out(2)'"),esq=(f"x:-1200,rotation:{rot-14}","x:0,duration:.34,ease:'back.out(1.1)'"),dir=(f"x:1200,rotation:{rot+14}","x:0,duration:.34,ease:'back.out(1.1)'"),cima=(f"y:-1500,rotation:{rot+6}","y:0,duration:.34,ease:'back.out(1.1)'"),baixo=(f"y:1500,rotation:{rot-6}","y:0,duration:.36,ease:'back.out(1.1)'"),sobe=(f"y:520,rotation:{rot}","y:0,duration:.4,ease:'back.out(1.2)'"),bate=(f"scale:2.6,opacity:0,rotation:{rot-6}","scale:1,opacity:1,duration:.16,ease:'power3.in'"))[ent]
            js.append(f'tl.fromTo("#{i}",{{{fr}}},{{{to},rotation:{rot}}},{t-(.1 if ent!="pop" else .04):.3f});'); ev(som or dict(pop="fita",sobe="papel",bate="foto",cima="papel",baixo="papel").get(ent,"foto"),t)
        if sai: ts,pr=sai; js.append(f'tl.to("#{i}",{{{pr},duration:.34,ease:"power2.in"}},{ts+V:.3f});')
        return i
    def fim(s,ate=None): b=ate or s.b; html.append(f'<div id="{s.k}" class="clip" style="z-index:{s.z}" data-start="{s.a:.3f}" data-duration="{b-s.a:.3f}" data-track-index="{s.z}"><div class="tela" id="{s.k}-t">{"".join(s.h)}</div></div>')
nw=[0]
def limpa(cor,t,lado=1):
    """pincelada do Thobias passa e troca a cena em t"""
    nw[0]+=1; i=f"w{nw[0]}"; html.append(f'<div id="{i}" class="clip" style="z-index:80" data-start="{t-.2:.3f}" data-duration=".42" data-track-index="80"><img id="{i}i" src="assets/pincel_{cor}.png" alt="" style="position:absolute;left:-310px;top:-190px" data-layout-allow-overflow></div>')
    js.append(f'tl.fromTo("#{i}i",{{x:{-1900*lado}}},{{x:0,duration:.2,ease:"power2.out"}},{t-.2:.3f});tl.to("#{i}i",{{x:{1900*lado},duration:.2,ease:"power2.in"}},{t+.01:.3f});'); ev("pena",t-.16)
soco=lambda k,t,e=1.09:js.append(f'tl.fromTo("#{k}-t",{{scale:{e}}},{{scale:1,duration:.3,ease:"power3.out"}},{t:.3f});')
FY=300; FXX=-60
def fachada(c,n): i=c.el(None,FXX,FY,1,bal=0,raw=(f'<img src="assets/{n}.png" alt="">',round(1968*FE),round(2464*FE))); return i
def porta(c,extra=""): return c.el(None,FXX,FY,1,bal=0,raw=(f'<div class="vao" style="left:{PX}px;top:{PY}px;width:{PW}px;height:{PH}px"><div class="fl" id="{c.k}-fl"><img src="assets/porta.png" alt="">{extra}</div></div>',round(1968*FE),round(2464*FE)))
# 1 a porta fechada; sobe e mostra o estoque
s2=Cena("s2",2.0,7.12,"teal",20,.2)
for a in (("pilha_de_caixas",430,-70,640,.5,None,"pop",-2),("caixote",400,330,690,.35,None,"pop",2),("palete",620,520,850,.8,None,"pop",1)): n,w,x,y,z,t,e,r=a; s2.el(mj(n,w),x,y,z,t,e,r)
s2.el(mj("luminaria",400),350,-150,.7,None,rot=0,bal=9); s2.el(txt("a gente alugou o ponto","t_alug",860,120,CREME,None,STO),110,330,.8,4.75,"pop",-3,sai=(5.72,"y:-700")); s2.el(mj("caixa_aberta",560),-60,1230,1.3,4.72,"esq",-3); s2.el(mj("carrinho",540),520,1190,1.6,5.16,"dir",3); s2.el(mj("chave",190),470,1180,1.9,5.64,"pop",24,som="chave"); s2.el(placa("p_coisas",780,400,VERM,linhas=(("AS COISAS",185,CREME,TEAL),("DO XEPA",185,CREME,TEAL)),cx=.8),150,240,1.0,5.96,"bate",-3)
s1=Cena("s1",0,4.72,None,40,.1); s1.el(None,0,0,0,bal=0,raw=('<img src="assets/ceu.png" alt="">',1080,1920)); s1.el(mj("copan",420),640,60,.3,None,rot=0,bal=0); s1.el(mj("igreja_santa_cecilia",560),-60,95,.5,None,bal=0)
fachada(s1,"fachada"); pl=placa("p_nasceu",620,400,VERM,linhas=(("COMO NASCEU O",120,CREME,TEAL),("Ó PRO CÊ VÊ",190,CREME,TEAL))); w,h,m=SZ[pl]
porta(s1,f'<img id="pl0" src="assets/{pl}.png" alt="" style="left:{(PW-w)/2:.0f}px;top:150px">')
js.append(f'tl.fromTo("#pl0",{{scale:1.25,rotation:-7}},{{scale:1,rotation:-3,duration:.3,ease:"power3.out"}},0);'); ev("foto",.03); ev("tit",.1)
js.append(f'tl.to("#s1-fl",{{y:{-PH*.93:.0f},duration:.95,ease:"power2.inOut"}},{2.0+V:.3f});'); SONS.append([2.0+V-.02,"porta-200",.0,1.15,-11]); SONS.append([3.0+V,"porta-200",1.9,.6,-10])
s1.el(mj("carrinho",330),735,1270,1.2,1.25,"dir",3); s1.el(txt("IA SER UM","t_iaser",470,130,VERM,None,STO),300,1395,1.3,3.04,"pop",-3); s1.el(placa("p_estoque",760,240,AZUL,"peças_06",(("ESTOQUE!",210,CREME,VERM),)),160,1500-20,1.5,3.6,"bate",-4)
js.append(f'tl.to("#s1-t",{{scale:4.2,duration:.5,ease:"power3.in"}},{4.22:.3f});tl.to("#s1-t",{{opacity:0,duration:.12}},{4.6:.3f});'); ev("pena",4.3)
# o céu de papel da cena 1 tem o vão da porta aberto
c=papel.convert("RGBA"); q=Image.new("L",(1080,1920),255); ImageDraw.Draw(q).polygon([(FXX+x*FE,FY+y*FE) for x,y in PORTA],fill=0); c.putalpha(q); c.save(A/"ceu.png")
s1.fim(); s2.fim(7.3)
# 3 pizzaria
s3=Cena("s3",7.19,9.62,"azul",22); limpa("azul",7.19); s3.el(mj("raios",1150,borda=0,sombra=0),-35,560,.2,None,bal=14); s3.el(mj("forno_a_lenha",840),120,740,.6,7.3,"baixo"); s3.el(txt("AÍ MUDOU","t_mudou",520,170,CREME,None,STO),280,262,.8,7.2,"pop",-3)
s3.el(txt("PIZZARIA!","t_pizz",850,400,CREME,VERM),115,410,1,8.4,"bate",-2); s3.el(mj("pizza",860),150,1160,1.7,8.0,"dir",-4); s3.fim(9.7)
# 4 o Bruno sem graça
s4=Cena("s4",9.59,12.72,"creme",24); limpa("verm",9.59,-1); s4.el(mj("serra_do_curral",1250),-90,900,.2,None,bal=0); s4.el(gente("massa",860),110,640,.8,9.5,"baixo",bal=1); s4.el(placa("p_bruno",380,140,AZUL,"peças_06",(("O BRUNO",110,CREME,VERM),)),80,620,1.1,9.62,"esq",-5)
s4.el(txt("TOPOU SER SÓCIO","t_socio",840,230,VERM,(113,199,203)),118,268,1,9.95,"cima",0); s4.el(mj("seta_curva",190),800,520,1.2,10.4,"pop",30); s4.el(placa("p_feliz",880,240,VERM,"peças_06",(("MAS NÃO TAVA FELIZ",220,CREME,TEAL),),.9),100,1320,1.4,11.16,"bate",-3); s4.el(mj("rabisco",200),500,425,1.2,11.75,"pop",8); s4.fim(12.8)
# 5 o buteco, na mesa do bar
s5=Cena("s5",12.69,17.2,"teal",26,.18); limpa("teal",12.69); s5.el(mj("luminaria",330),-90,-90,.4,None,bal=10); s5.el(mj("luminaria",331),850,-110,.4,None,bal=-10); s5.el(gente("fala",640),-40,890,.7,12.95,"esq"); s5.el(gente("tuira",700),440,980,.75,13.55,"dir"); s5.el(mj("mesa_de_bar",860),110,1400,1.4,13.15,"baixo",som="brinde",bal=0)
s5.el(txt("NO BAR,","t_nobar",620,330,CREME,VERM),230,380,.8,13.1,"bate",-3,sai=(14.36,"y:-900")); b=s5.el(mj("balao",800),150,215,1,14.72,"pop",0,bal=0); s5.el(txt("SEMPRE QUIS","t_quis",560,170,VERM,CREME),270,365,1,15.12,"bate",-2,bal=0); s5.el(txt("TER UM BUTECO!","t_bute",650,200,VERM,CREME),225,515,1,15.95,"bate",-2,bal=0); s5.fim(17.3)
# 6 acabou a pizzaria
s6=Cena("s6",17.2,18.87,"azul",28); limpa("creme",17.2,-1); s6.el("forno_a_lenha_840",120,740,.6,None,rot=0,sai=(18.38,"y:1500,rotation:-24")); s6.el("pizza_860",150,1160,1.5,None,rot=-4,sai=(18.3,"y:1300,rotation:50")); s6.el(txt("ACABOU","t_acab",860,300,CREME,VERM),110,265,1,17.12,"bate",-2); s6.el(txt("A PIZZARIA","t_apizz",760,230,CREME,VERM),160,520,1,17.76,"bate",-2); s6.el(mj("xis",900),90,820,1.7,17.45,"bate",0,som="foto",sai=(18.42,"y:1500,rotation:12")); s6.fim(18.95)
# 7 a reunião
s7=Cena("s7",18.87,22.95,"verm",30,.14); limpa("verm",18.87)
for x,y,r,z in((-90,660,-14,.2),(600,640,12,.25),(180,930,6,.3)): s7.el(mj("papeis",560),x,y,z,None,rot=r,bal=3)
s7.el(gente("dedo",980,.565),50,760,.8,19.04,"baixo",bal=2.2); s7.el(mj("papeis",640),-120,1420,1.5,None,rot=8,bal=0); s7.el(mj("papeis",641),500,1400,1.6,None,rot=-9,bal=0); s7.el(txt("NA REUNIÃO,","t_reun",620,190,CREME,TEAL),110,262,1,19.04,"cima",-2); s7.el(txt("O TEMPO TODO","t_tempo",800,190,CREME,TEAL),140,415,1,19.72,"bate",-2)
s7.el(placa("p_isso",600,170,CREME,"peças_06",(("Ó PRO CÊ VÊ ISSO",130,VERM,None),)),75,1290,1.2,20.48,"pop",-5,som="brinde"); s7.el(placa("p_aqui",640,170,AZUL,"peças_06",(("Ó PRO CÊ VÊ AQUILO",130,CREME,VERM),)),340,1440,1.7,21.44,"pop",4,som="brinde")
for k,(x,y,r,c1,c2,t) in enumerate(((80,640,-7,TEAL,CREME,21.75),(620,1215,5,CREME,VERM,21.95),(610,600,4,AZUL,CREME,22.15),(70,1130,5,CREME,TEAL,22.35))): s7.el(placa(f"p_v{k}",370,125,c1,"peças_06",(("Ó PRO CÊ VÊ",95,c2,None),)),x,y,1.2+.2*k,t,"pop",r)
s7.fim()
# 8 e 9 a Tuíra repete, o Bruno pergunta
s8=Cena("s8",22.95,24.6,"azul",32,.22); soco("s8",22.95); ev("foto",22.95); s8.el(mj("raios",1300,borda=0,sombra=0),-110,280,.2,None,bal=16); s8.el(gente("tuira",930),75,610,.6,None,bal=1); s8.el(placa("p_tuira",380,140,VERM,"peças_06",(("A TUÍRA",110,CREME,TEAL),)),140,300,.8,22.86,"esq",-5); s8.el(placa("p_ela",860,260,VERM,"peças_06",(("“Ó PRO CÊ VÊ!”",230,CREME,TEAL),)),110,1310,1,23.5,"bate",-3); s8.fim()
s9=Cena("s9",24.6,26.62,"amar",34,.22); soco("s9",24.6); ev("foto",24.6); s9.el(mj("estouro",1250,borda=0,sombra=0),-85,300,.2,None,bal=12); s9.el(gente("fala",860),110,500,.6,None,bal=1); s9.el(placa("p_ele",380,140,AZUL,"peças_06",(("O BRUNO",110,CREME,VERM),)),590,300,1,24.55,"dir",5); s9.el(placa("p_oce",560,170,CREME,"peças_06",(("“Ó PRO CÊ VÊ",150,VERM,None),)),80,1190,1.1,25.05,"bate",-4); s9.el(placa("p_oque",800,300,VERM,"peças_05",(("O QUÊ?”",290,CREME,TEAL),)),160,1330,1,25.76,"bate",-2); s9.fim(26.75)
# 10 o nome pintado na placa
s10=Cena("s10",26.62,28.95,"creme",36); limpa("azul",26.62); s10.el(txt("O NOME, BRUNO!","t_onome",880,250,VERM,(113,199,203)),100,275,1,26.66,"bate",-2); pp=placa("p_nome",960,460,AZUL,"peças_05"); s10.el(pp,60,600,.6,26.6,"baixo",-2,bal=0)
nm=txt("Ó PRO CÊ VÊ","t_nome",820,330,CREME,VERM); w,h,m=SZ[nm]; s10.el(None,130,830-h//2,.6,bal=0,rot=-2,raw=(f'<img id="pinta" src="assets/{nm}.png" alt="">',w,h)); js.append(f'tl.fromTo("#pinta",{{clipPath:"inset(-10% 100% -10% 0%)"}},{{clipPath:"inset(-10% 0% -10% 0%)",duration:.95,ease:"none"}},{26.98:.3f});')
i=s10.el(mj("mao_pincel",560),60,760,.6,None,bal=0); js.append(f'tl.fromTo("#{i}",{{x:900,y:500}},{{x:60,y:0,duration:.24,ease:"power2.out"}},26.74);tl.to("#{i}",{{x:900,duration:.95,ease:"none"}},26.98);tl.to("#{i}",{{keyframes:[{{y:-90}},{{y:70}},{{y:-90}},{{y:70}},{{y:0}}],duration:.95,ease:"none"}},26.98);'); SONS+= [[26.98,"pena-2367",.03,.45,-13],[27.42,"pena-2369",.02,.45,-13]]
s10.el(txt("CÊ JÁ DEU O NOME!","t_deu",900,230,VERM,(113,199,203)),90,1170,1.1,27.6,"bate",-2); s10.el(mj("lata_de_tinta",430),40,1420,1.5,27.0,"baixo",-4); s10.el(mj("dedo",330),640,1400,1.6,28.0,"baixo",8); s10.fim(29.05)
# 11 a casa abre
s11=Cena("s11",28.95,32.55,"creme",38,.12); limpa("verm",28.95,-1); s11.el(mj("serra_do_curral",760),-120,130,.2,30.2,"sobe",bal=0); s11.el(mj("igreja_pampulha",520),-20,235,.4,30.45,"sobe",bal=0); s11.el("copan_420",640,60,.3,31.2,"sobe",bal=0)
fachada(s11,"aberta"); i=fachada(s11,"fachada"); porta(s11); js.append(f'tl.to("#s11-fl",{{y:{-PH:.0f},duration:.62,ease:"power2.inOut"}},29.0);tl.to("#{i}",{{opacity:0,duration:.05}},29.6);tl.to("#s11-fl",{{opacity:0,duration:.05}},29.6);'); SONS+= [[28.98,"porta-1534",.1,1.0,-11]]; soco("s11",29.62,1.05); ev("foto",29.62)
s11.el(placa("p_belo",900,200,VERM,"peças_06",(("BUTECO BELO-HORIZONTINO",170,CREME,TEAL),),.9),90,1270,1,30.0,"bate",-2); s11.el(placa("p_sp",620,180,AZUL,"peças_06",(("EM SÃO PAULO",150,CREME,VERM),)),230,1455,1.5,31.1,"bate",2); s11.el(mj("pao_de_queijo",330),-120,1480,1.8,30.6,"esq",-6); s11.el(mj("copo_de_cerveja",230),850,1430,1.8,31.45,"dir",6,som="brinde")
js.append('tl.to("#s11-t",{scale:3.6,duration:.36,ease:"power3.in"},32.19);'); ev("pena",32.2); s11.fim()
# 12 a casa cheia de verdade e o serviço
VID=[("casa",2.12,.8,.95,32.55),("balcao",6.17,.9,.95,33.5)]
for n,i,d,s,a in VID: clipe(n,i,d,s); html.append(f'<video id="v-{n}" class="clip" muted playsinline src="assets/{n}.mp4" style="z-index:39" data-start="{a:.3f}" data-duration="{s:.3f}" data-track-index="39"></video>')
ev("foto",33.5); X=34.45; DUR=39.2
s12=Cena("s12",X-.02,DUR,"creme",42,.05); limpa("creme",X); v=X-V; s12.el(None,0,800,0,bal=0,raw=('<div style="width:1080px;height:1300px;background:url(assets/f_teal.jpg)"></div>',1080,1300)); s12.el("logo",160,330,.6,v+.15,"bate",0,bal=0)
s12.el(placa("p_fim",920,190,VERM,"peças_06",(("BUTECO BELO-HORIZONTINO EM SÃO PAULO",130,CREME,None),),.9),80,715,1,v+.4,"bate",-1.5,bal=0)
for k,(t,y,tam,tt) in enumerate((("Sem reserva, por ordem de chegada",960,66,.7),("R. Jaguaribe, 522 · Vila Buarque",1050,66,.85),("quarta a sexta, das 16h à meia-noite",1165,54,1.05),("sábado, do meio-dia à meia-noite",1235,54,1.15),("domingo, do meio-dia às 20h",1305,54,1.25))): n=txt(t,f"s_{k}",920,tam,CREME,None,STO); s12.el(n,(1080-SZ[n][0])//2+12,y,.5,v+tt,"pop",0,bal=0,som="nada")
n=txt("@OPCV.UAI   ·   XEPA.CC/OPCV","s_rede",800,100,CREME,VERM); s12.el(n,(1080-SZ[n][0])//2+12,1420,.5,v+1.45,"bate",0,bal=0)
s12.el("pao_de_queijo_330",20,1590,1.5,v+.9,"esq",-6); s12.el("copo_de_cerveja_230",820,1560,1.5,v+1.1,"dir",6,som="brinde"); ev("tit",X+.45); s12.fim()
(P/"index.html").write_text(f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><script src="assets/gsap.min.js"></script><style>
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#378793}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}
.clip{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden}}video{{object-fit:cover}}.tela,.bg,.ly{{position:absolute;inset:0}}.bg{{background-size:cover}}.tela{{transform-origin:47% 50%}}.ly{{transform-origin:540px 900px}}
.id,.in{{position:absolute}}.in{{inset:0}}.in img{{position:absolute;left:0;top:0}}.vao{{position:absolute;overflow:hidden}}.fl{{position:absolute;inset:0}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{chr(10).join(html)}
</div><script>const tl=gsap.timeline({{paused:true}});{chr(10).join(js)}
tl.to({{}},{{duration:.01}},{DUR-.02});window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;</script></body></html>''')
(P/"eventos4.json").write_text(json.dumps(dict(dur=DUR,voz=V,ev=sorted(EV,key=lambda e:e[1]),sons=SONS),indent=1)); print(len(SZ),"peças",len(EV),"eventos",DUR,"s")
