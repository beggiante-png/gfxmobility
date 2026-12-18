# Stories 1080x1920 do Açaí do Tubarão: lançamento da garrafa de 400 ml. Rodar: python3 gerar.py
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import os,math
H=os.path.dirname(os.path.abspath(__file__))
FO=os.path.abspath(H+'/../../pendente-publicar/acaidotubarao/alterados/.vercel/output/static/fotos/')+'/'
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,HH=1080,1920;YEL=(255,214,0);WH=(255,255,255);DK=(22,16,24);PUR=(110,20,200);ROX=(168,85,247)
def F(s):return ImageFont.truetype(FB,s)
def bg(v=0):
    im=Image.new('RGB',(W,HH));d=ImageDraw.Draw(im)
    for y in range(HH):
        k=y/HH;d.line((0,y,W,y),fill=(int(88-38*k),int(14+2*k),int(170-60*k)))
    im=im.convert('RGBA');ov=Image.new('RGBA',(W,HH),(0,0,0,0));o=ImageDraw.Draw(ov)
    for i in range(-3,8):o.polygon([(i*260+v*40,0),(i*260+90+v*40,0),(i*260+990+v*40,HH),(i*260+900+v*40,HH)],fill=(255,255,255,9))
    for (x,y,r) in [(80,300+v*60,150),(1000,1250-v*80,200),(900,160,90)]:o.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,8))
    return Image.alpha_composite(im,ov)
def cond(txt,size,fill,sx=1.0):
    f=F(size);t=Image.new('RGBA',(int(f.getlength(txt))+30,int(size*1.5)),(0,0,0,0));ImageDraw.Draw(t).text((15,5),txt,font=f,fill=fill)
    bb=t.getbbox();t=t.crop(bb)
    return t.resize((max(1,int(t.width*sx)),t.height),Image.LANCZOS) if sx!=1 else t
def put(im,t,cx,y):im.alpha_composite(t,(int(cx-t.width/2),int(y)));return y+t.height
def shadow(im,xy,r,off=18,blur=16,a=120):
    sh=Image.new('RGBA',(W,HH),(0,0,0,0));x0,y0,x1,y1=xy;ImageDraw.Draw(sh).rounded_rectangle((x0,y0+off,x1,y1+off),r,fill=(0,0,0,a));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
def autocrop(name):
    im=Image.open(FO+name).convert('RGB');px=im.load();w,h=im.size;cols=[]
    for x in range(w):
        vals=[sum(px[x,y]) for y in range(0,h,8)];m=sum(vals)/len(vals);cols.append(sum((v-m)**2 for v in vals)/len(vals))
    ok=[x for x,v in enumerate(cols) if v>900];return im.crop((min(ok),0,max(ok)+1,h)) if ok else im
def photo(im,name,box,r=44,focus=0.5,crop=True):
    x0,y0,x1,y1=box;w,h=x1-x0,y1-y0;p=autocrop(name) if crop else Image.open(FO+name).convert('RGB')
    s=max(w/p.width,h/p.height);p=p.resize((int(p.width*s)+1,int(p.height*s)+1),Image.LANCZOS)
    ox=int((p.width-w)*0.5);oy=int((p.height-h)*focus);p=p.crop((ox,oy,ox+w,oy+h))
    m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,fill=255)
    shadow(im,box,r);t=p.convert('RGBA');t.putalpha(m);im.alpha_composite(t,(x0,y0))
    ImageDraw.Draw(im).rounded_rectangle(box,r,outline=(255,255,255,70),width=3)
def logo(im,cy=170,s=210):
    l=Image.open(FO+'logo.png').convert('RGBA').resize((s,s),Image.LANCZOS)
    sh=Image.new('RGBA',(s+80,s+80),(0,0,0,0));ImageDraw.Draw(sh).ellipse((40,56,s+40,s+56),fill=(0,0,0,110));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)),(W//2-s//2-40,cy-s//2-40));im.alpha_composite(l,(W//2-s//2,cy-s//2))
def pill(im,text,y,fill=YEL,tc=DK,size=50):
    f=F(size);w=int(f.getlength(text)+120);x0=(W-w)//2;shadow(im,(x0,y,x0+w,y+112),56,12,10,100)
    d=ImageDraw.Draw(im);d.rounded_rectangle((x0,y,x0+w,y+112),56,fill=fill);d.text((W//2,y+58),text,font=f,fill=tc,anchor='mm');return y+112
def foot(im):
    d=ImageDraw.Draw(im);d.text((W//2,1850),'Link na bio · @acaidotubarao01',font=F(34),fill=(220,200,255),anchor='mm')
def badge(im,cx,cy,r,top,main,sub=None,rot=-12,fill=YEL,tc=DK):
    s=r*2+80;t=Image.new('RGBA',(s,s),(0,0,0,0));d=ImageDraw.Draw(t);c=s//2
    pts=[]
    for i in range(48):
        a=i*math.pi/24;rr=r if i%2==0 else r*0.92;pts.append((c+math.cos(a)*rr,c+math.sin(a)*rr))
    d.polygon(pts,fill=fill);d.ellipse((c-r*0.82,c-r*0.82,c+r*0.82,c+r*0.82),outline=tc,width=5)
    tt=cond(top,int(r*0.26),tc) if top else None;mm=cond(main,int(r*0.5),tc);ss=cond(sub,int(r*0.24),tc) if sub else None
    hh=(tt.height+8 if tt else 0)+mm.height+(ss.height+8 if ss else 0);y=c-hh//2
    if tt:t.alpha_composite(tt,(c-tt.width//2,y));y+=tt.height+8
    t.alpha_composite(mm,(c-mm.width//2,y));y+=mm.height+8
    if ss:t.alpha_composite(ss,(c-ss.width//2,y))
    t=t.rotate(rot,resample=Image.BICUBIC);sh=Image.new('RGBA',(s,s),(0,0,0,0));sh.paste((0,0,0,110),(0,0),t.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(12))
    im.alpha_composite(sh,(cx-c+6,cy-c+14));im.alpha_composite(t,(cx-c,cy-c))
def title(im,lines,y,size,fills=None,gap=6):
    for i,l in enumerate(lines):
        t=cond(l,size,(fills[i] if fills else WH));o=cond(l,size,(0,0,0,150))
        im.alpha_composite(o,(int(W/2-t.width/2+5),y+6));y=put(im,t,W/2,y)+gap
    return y
def bottle(im,cx,base,h,body=(70,14,110),cap=(20,18,24),label=True):
    w=int(h*0.36);x0=cx-w//2;top=base-h
    t=Image.new('RGBA',(w+60,h+60),(0,0,0,0));d=ImageDraw.Draw(t);ox=30;oy=30
    nk=int(w*0.62);d.rounded_rectangle((ox+(w-nk)//2,oy,ox+(w+nk)//2,oy+int(h*0.12)),10,fill=cap)
    d.rounded_rectangle((ox+(w-nk)//2-4,oy+int(h*0.10),ox+(w+nk)//2+4,oy+int(h*0.16)),6,fill=(235,235,240))
    d.rounded_rectangle((ox,oy+int(h*0.17),ox+w,oy+h),int(w*0.28),fill=body)
    d.rounded_rectangle((ox+int(w*0.1),oy+int(h*0.3),ox+int(w*0.9),oy+int(h*0.93)),int(w*0.2),fill=(235,225,245))
    d.rounded_rectangle((ox+int(w*0.1),oy+int(h*0.3),ox+int(w*0.9),oy+int(h*0.55)),int(w*0.2),fill=(95,25,150))
    d.ellipse((ox+w*0.22,oy+h*0.18,ox+w*0.7,oy+h*0.26),fill=(255,255,255,70))
    l=Image.open(FO+'logo.png').convert('RGBA').resize((int(w*0.6),int(w*0.6)),Image.LANCZOS)
    if label:t.alpha_composite(l,(ox+(w-l.width)//2,oy+int(h*0.6)))
    sh=Image.new('RGBA',t.size,(0,0,0,0));ImageDraw.Draw(sh).ellipse((ox,oy+h-10,ox+w,oy+h+22),fill=(0,0,0,120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)),(cx-w//2-30,base-h-30));im.alpha_composite(t,(cx-w//2-30,base-h-30))
def save(im,n):im.convert('RGB').save(H+'/'+n,quality=92,optimize=True);print(n)

# 1) NOVIDADE
im=bg(0);logo(im)
y=title(im,['NOVIDADE!'],330,150,[YEL])
y=title(im,['AGORA TEM A GARRAFA'],y+4,62)
photo(im,'p_g0.jpg',(150,640,930,1350),60,0.35)
badge(im,800,700,150,'GARRAFA','400ml',None,-10)
t=cond('R$ 20,00',150,YEL);y=put(im,t,W/2,1395)
title(im,['gelada, cremosa e bem maior!'],y+12,50,[(235,220,255,255)])
pill(im,'Peça no cardápio digital',1700);foot(im);save(im,'story-1-novidade-400ml.jpg')
# 2) PROMOÇÃO
im=bg(1);logo(im)
title(im,['PROMOÇÃO'],330,140,[YEL])
photo(im,'t_about.jpg',(110,560,970,1000),56,0.5)
shadow(im,(90,960,990,1390),60,16,14,120);d=ImageDraw.Draw(im);d.rounded_rectangle((90,960,990,1390),60,fill=YEL)
put(im,cond('2 GARRAFAS DE 400 ml',62,DK),W/2,995);put(im,cond('R$ 40,00',170,(110,20,200)),W/2,1080)
put(im,cond('R$ 20,00 cada',46,DK),W/2,1295)
y=put(im,cond('+ TAXA DE ENTREGA GRÁTIS',58,WH),W/2,1470);put(im,cond('até 5 km da loja',44,(235,220,255,255)),W/2,y+14)
pill(im,'Peça pelo link da bio',1700);foot(im);save(im,'story-2-promocao-2x400ml.jpg')
# 3) ESCOLHA O TAMANHO
im=bg(2);logo(im,160,190)
title(im,['ESCOLHA','SEU TAMANHO'],310,88,[WH,YEL],gap=26)
for cx,h,tam,pr,novo in [(300,520,'300 ml','R$ 15,00',False),(780,680,'400 ml','R$ 20,00',True)]:
    x0,x1=cx-215,cx+215;shadow(im,(x0,610,x1,1500),60,14,12,100);d=ImageDraw.Draw(im);d.rounded_rectangle((x0,610,x1,1500),60,fill=(40,14,78),outline=(255,214,0) if novo else (150,110,220),width=6 if novo else 3)
    bottle(im,cx,1190,h)
    put(im,cond(tam,80,YEL if novo else WH),cx,1235);put(im,cond(pr,62,WH),cx,1345)
    if novo:badge(im,x1-45,650,85,None,'NOVO',None,14)
put(im,cond('Mais açaí, mais sabor, mais Tubarão!',44,(235,220,255,255)),W/2,1560)
pill(im,'Peça no cardápio digital',1700);foot(im);save(im,'story-3-tamanhos.jpg')
# 4) TAXA GRÁTIS
im=bg(0);logo(im,170,210)
y=title(im,['ENTREGA'],330,150,[WH]);y=title(im,['GRÁTIS'],y-10,230,[YEL])
cx,cy=W//2,1060
ov=Image.new('RGBA',(W,HH),(0,0,0,0));o=ImageDraw.Draw(ov)
for r,a in [(400,26),(300,34),(200,46)]:o.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(255,214,0,a),outline=(255,214,0,150),width=4)
im.alpha_composite(ov)
d=ImageDraw.Draw(im);d.line((cx,cy,cx+283,cy-283),fill=(255,255,255,200),width=6)
t=cond('5 km',92,YEL);im.alpha_composite(t,(cx+215,cy-110))
pin=Image.new('RGBA',(260,320),(0,0,0,0));pd=ImageDraw.Draw(pin);pd.polygon([(130,310),(20,130),(240,130)],fill=(236,52,76));pd.ellipse((10,10,250,250),fill=(236,52,76));pd.ellipse((60,60,200,200),fill=WH)
l=Image.open(FO+'logo.png').convert('RGBA').resize((140,140),Image.LANCZOS);pin.alpha_composite(l,(60,60))
sh=Image.new('RGBA',pin.size,(0,0,0,0));sh.paste((0,0,0,110),(0,0),pin.split()[3]);im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)),(cx-130+8,cy-300+16));im.alpha_composite(pin,(cx-130,cy-300))
box_y=1470;shadow(im,(110,box_y,970,box_y+180),50,14,12,100);d=ImageDraw.Draw(im);d.rounded_rectangle((110,box_y,970,box_y+180),50,fill=DK)
put(im,cond('Leve 2 ou mais garrafas',58,WH),W/2,box_y+32);put(im,cond('e receba sem pagar a taxa',50,YEL),W/2,box_y+108)
pill(im,'Peça pelo link da bio',1690,size=44);foot(im);save(im,'story-4-entrega-gratis.jpg')
# 5) SABORES + COMPLEMENTOS
im=bg(1);logo(im,160,190)
y=title(im,['SABORES 400 ml'],300,100,[YEL]);put(im,cond('R$ 20,00 cada',56,WH),W/2,y+16)
fl=[('Nutella com Ninho',(122,74,44)),('Nutella com Morango',(196,60,84)),('Ninho com Morango',(236,170,190))]
for i,(n,c) in enumerate(fl):
    y0=500+i*180;shadow(im,(110,y0,970,y0+152),46,12,10,90);d=ImageDraw.Draw(im);d.rounded_rectangle((110,y0,970,y0+152),46,fill=(255,255,255))
    d.ellipse((140,y0+20,252,y0+132),fill=c);d.ellipse((164,y0+38,198,y0+70),fill=(255,255,255,170))
    d.text((280,y0+76),n,font=F(50),fill=(60,20,110),anchor='lm');pass
shadow(im,(110,1100,970,1480),50,14,12,100);d=ImageDraw.Draw(im);d.rounded_rectangle((110,1100,970,1480),50,fill=DK)
put(im,cond('TURBINE COM COMPLEMENTOS',46,YEL),W/2,1140)
chips=[('Morango',5),('Leite Ninho',3),('Nutella',5),('Leite condensado',3),('Mousse maracujá',5),('Mousse cupuaçu',5)]
f=F(30);fp=F(28)
for i,(n,p) in enumerate(chips):
    x=140+(i%2)*420;y=1250+(i//2)*70
    d.text((x,y),n,font=f,fill=WH,anchor='lm');d.text((x+f.getlength(n)+12,y),'+R$%d'%p,font=fp,fill=YEL,anchor='lm')
put(im,cond('Sabores sujeitos à disponibilidade do dia',34,(215,195,245,255)),W/2,1520)
pill(im,'Monte a sua no cardápio digital',1700,size=44);foot(im);save(im,'story-5-sabores.jpg')
# 6) COMO PEDIR
im=bg(2);logo(im,230,330)
y=title(im,['DÁ UMA MORDIDA'],470,90,[WH]);y=title(im,['NESSE SABOR!'],y+6,116,[YEL])
steps=[('1','Abra o link da bio'),('2','Escolha suas garrafas'),('3','Receba em casa')]
for i,(n,tx) in enumerate(steps):
    y0=860+i*190;shadow(im,(120,y0,960,y0+150),75,12,10,90);d=ImageDraw.Draw(im);d.rounded_rectangle((120,y0,960,y0+150),75,fill=WH)
    d.ellipse((135,y0+15,255,y0+135),fill=PUR);d.text((195,y0+78),n,font=F(80),fill=YEL,anchor='mm');d.text((290,y0+78),tx,font=F(48),fill=(60,20,110),anchor='lm')
put(im,cond('2 garrafas de 400 ml por R$ 40,00',48,YEL),W/2,1470);put(im,cond('+ entrega grátis até 5 km',44,WH),W/2,1545)
pill(im,'@acaidotubarao01',1690);d=ImageDraw.Draw(im);d.text((W//2,1850),'Link na bio · Aberto todos os dias',font=F(34),fill=(220,200,255),anchor='mm');save(im,'story-6-como-pedir.jpg')
