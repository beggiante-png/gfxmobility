# Gera os stories (1080x1920) do Açaí com Bobagem com as fotos do cardápio. Rodar: python3 gerar_stories.py
import os,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
H=os.path.dirname(os.path.abspath(__file__));F=H+'/../alterados/.vercel/output/static/fotos/';OUT=H+'/../stories/'
os.makedirs(OUT,exist_ok=True)
W,Hh=1080,1920
FD='/usr/share/fonts/opentype/inter/'
def fnt(n,s):return ImageFont.truetype(FD+n,s)
BLK='InterDisplay-Black.otf';BLKI='InterDisplay-BlackItalic.otf';XB='Inter-ExtraBold.otf';BD='Inter-Bold.otf';MD='Inter-Medium.otf'
ROXO=(59,15,107);ROXO2=(106,27,154);ROSA=(236,72,153);LAR=(255,153,0);AM=(255,214,64);BR=(255,255,255);CRE=(255,246,226)
WA='(28) 99943-8743';IG='@acai.combobagem2026'
def ld(n,mode='RGB'):return Image.open((H+'/fontes/'+n.replace('p_g300','g300').replace('p_g500','g500').replace('p_trufado','trufado')) if n in('p_g300.jpg','p_g500.jpg','p_trufado.jpg') else F+n).convert(mode)
def grad(c1,c2,w=W,h=Hh):
    g=Image.new('RGB',(1,h));
    for y in range(h):
        t=y/(h-1);g.putpixel((0,y),tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3)))
    return g.resize((w,h))
def conf(im,seed=1,n=70,pal=(AM,ROSA,LAR,(120,220,120),(120,200,255))):
    r=random.Random(seed);d=ImageDraw.Draw(im,'RGBA')
    for _ in range(n):
        x=r.randint(0,W);y=r.randint(0,Hh);c=r.choice(pal);s=r.randint(10,26);a=r.randint(90,190)
        if r.random()<.5:d.ellipse((x,y,x+s,y+s),fill=c+(a,))
        else:
            ov=Image.new('RGBA',(s*4,s*4),(0,0,0,0));od=ImageDraw.Draw(ov);od.rounded_rectangle((s,s*1.6,s*3,s*2.4),s//3,fill=c+(a,));ov=ov.rotate(r.randint(0,180),expand=1);im.paste(ov,(x,y),ov)
def shadow(im,box,rad,off=18,blur=28,al=110):
    sh=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(sh);x0,y0,x1,y1=box;d.rounded_rectangle((x0,y0+off,x1,y1+off),rad,fill=(0,0,0,al));sh=sh.filter(ImageFilter.GaussianBlur(blur));im.alpha_composite(sh)
def card(im,box,rad=56,fill=BR+(255,)):
    shadow(im,box,rad);d=ImageDraw.Draw(im);d.rounded_rectangle(box,rad,fill=fill)
def txt(d,xy,s,f,fill=BR,anchor='la',stroke=0,sc=(0,0,0)):d.text(xy,s,font=f,fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=sc)
def wrap(d,s,f,maxw):
    out=[];cur=''
    for w in s.split():
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw:cur=t
        else:out.append(cur);cur=w
    out.append(cur);return out
def pill(im,cx,y,s,f,bg=AM,fg=ROXO,px=52,py=26):
    d=ImageDraw.Draw(im);w=d.textlength(s,font=f)+2*px;h=f.size+2*py;box=(cx-w/2,y,cx+w/2,y+h);shadow(im,tuple(map(int,box)),int(h/2),10,16,90);d.rounded_rectangle(box,h/2,fill=bg);d.text((cx,y+h/2),s,font=f,fill=fg,anchor='mm');return y+h
def circ(src,s):
    im=src.resize((s,s),Image.LANCZOS).convert('RGBA');m=Image.new('L',(s*3,s*3),0);ImageDraw.Draw(m).ellipse((0,0,s*3-1,s*3-1),fill=255);m=m.resize((s,s),Image.LANCZOS);im.putalpha(m);return im
def logo(im,cx,cy,s):
    lg=circ(ld('logo.png','RGBA').convert('RGB'),s);ring=Image.new('RGBA',(s+30,s+30),(0,0,0,0));ImageDraw.Draw(ring).ellipse((0,0,s+29,s+29),fill=BR+(255,))
    sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).ellipse((cx-s//2-15,cy-s//2-5,cx+s//2+15,cy+s//2+25),fill=(0,0,0,110));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)))
    im.alpha_composite(ring,(cx-s//2-15,cy-s//2-15));im.alpha_composite(lg,(cx-s//2,cy-s//2))
def cover(src,w,h,fx=.5,fy=.5):
    r=max(w/src.width,h/src.height);s=src.resize((int(src.width*r)+1,int(src.height*r)+1),Image.LANCZOS);x=int((s.width-w)*fx);y=int((s.height-h)*fy);return s.crop((x,y,x+w,y+h))
def rcrop(im,r):
    m=Image.new('L',(im.width*2,im.height*2),0);ImageDraw.Draw(m).rounded_rectangle((0,0,im.width*2-1,im.height*2-1),r*2,fill=255);m=m.resize(im.size,Image.LANCZOS);o=im.convert('RGBA');o.putalpha(m);return o
def footer(im,y=1700,dark=False):
    d=ImageDraw.Draw(im);c=ROXO if dark else BR
    txt(d,(W/2,y),'Delivery todos os dias · 13h às 23h',fnt(XB,38),c,'mm')
    txt(d,(W/2,y+62),'Cachoeiro de Itapemirim · '+IG,fnt(MD,34),c,'mm')
def save(im,n):im.convert('RGB').save(OUT+n,quality=94,optimize=True);print(n)
def cta(im,y,s='PEÇA PELO LINK DA BIO'):return pill(im,W//2,y,s,fnt(BLK,48),AM,ROXO)
T=ld('p_g500.jpg')
# 1 CAPA
bg=cover(T,W,Hh,.5,.55).filter(ImageFilter.GaussianBlur(2)).convert('RGBA')
ov=grad((40,8,80),(106,27,154));ov.putalpha(0);ov=ov.convert('RGBA');ov.putalpha(Image.new('L',(W,Hh),125));bg.alpha_composite(ov)
im=bg;conf(im,3,60);d=ImageDraw.Draw(im)
logo(im,W//2,430,560)
txt(d,(W/2,860),'Alegria e sabor',fnt(BLK,112),BR,'mm',6,ROXO)
txt(d,(W/2,985),'em cada garrafa!',fnt(BLKI,124),AM,'mm',6,ROXO)
for i,l in enumerate(wrap(d,'Açaí na garrafa e açaí trufado, geladinho, cremoso e do jeito que você gosta.',fnt(BD,48),860)):txt(d,(W/2,1100+i*66),l,fnt(BD,48),BR,'mm')
cta(im,1330);footer(im,1640);save(im,'story-1-capa.jpg')
# 2 GARRAFAS
im=grad(ROXO2,ROXO).convert('RGBA');conf(im,5);d=ImageDraw.Draw(im)
logo(im,W//2,190,230)
txt(d,(W/2,400),'AÇAÍ NA',fnt(BLK,120),BR,'mm',5,ROXO);txt(d,(W/2,520),'GARRAFA',fnt(BLK,150),AM,'mm',6,ROXO)
for k,(fn,nm,pr,cr) in enumerate([('p_g300.jpg','300 ml','15',(.62,.5)),('p_g500.jpg','500 ml','20',(.5,.5))]):
    x0=70+k*500;box=(x0,640,x0+440,1480);card(im,box,60,CRE+(255,))
    b=cover(ld(fn),400,640,cr[0],cr[1]);im.alpha_composite(rcrop(b,36),(x0+20,660))
    d=ImageDraw.Draw(im);txt(d,(x0+220,1342),nm,fnt(XB,50),ROXO,'mm')
    pb=(x0+60,1385,x0+380,1465);d.rounded_rectangle(pb,40,fill=LAR);txt(d,(x0+220,1425),'R$ '+pr+',00',fnt(BLK,56),BR,'mm')
txt(d,(W/2,1560),'Escolha o seu tamanho',fnt(BD,46),BR,'mm')
cta(im,1620,'PEÇA PELO LINK DA BIO');save(im,'story-2-garrafas.jpg')
# 3 TRUFADO
im=grad((255,196,60),(255,120,30)).convert('RGBA');conf(im,8,60,(ROXO,ROSA,BR,ROXO2));d=ImageDraw.Draw(im)
txt(d,(W/2,150),'NOVIDADE NO CARDÁPIO',fnt(XB,44),ROXO,'mm')
txt(d,(W/2,290),'AÇAÍ',fnt(BLK,160),ROXO,'mm');txt(d,(W/2,440),'TRUFADO',fnt(BLK,160),ROXO,'mm',0)
cp=ld('p_trufado.jpg').crop((100,270,860,1030)).resize((620,620),Image.LANCZOS);shadow(im,(230,540,850,1160),310,18,30,120);im.alpha_composite(circ(cp,620),(230,540))
sx,sy=870,760;d=ImageDraw.Draw(im);d.ellipse((sx-130,sy-130,sx+130,sy+130),fill=ROXO,outline=AM,width=8);txt(d,(sx,sy-46),'400 ml',fnt(BLK,44),AM,'mm');txt(d,(sx,sy+16),'R$30',fnt(BLK,76),BR,'mm')
txt(d,(W/2,1230),'Recheio lateral, no meio e em cima',fnt(XB,44),ROXO,'mm')
for i,(nm,c) in enumerate([('Morango',ROSA),('Maracujá',(240,170,0)),('Nutella',(110,60,30)),('Ninho',(120,120,200))]):
    x=140+(i%2)*420;y=1310+(i//2)*130;box=(x,y,x+360,y+100);shadow(im,box,50,8,14,80);d=ImageDraw.Draw(im);d.rounded_rectangle(box,50,fill=BR);d.ellipse((x+22,y+22,x+78,y+78),fill=c);txt(d,(x+105,y+50),nm,fnt(XB,42),ROXO,'lm')
cta(im,1610);txt(ImageDraw.Draw(im),(W/2,1790),'Delivery todos os dias · 13h às 23h',fnt(XB,38),ROXO,'mm');save(im,'story-3-trufado.jpg')
# 4 FOTO
im=cover(T,W,Hh,.5,.62).filter(ImageFilter.UnsharpMask(2,80,2)).convert('RGBA');g=Image.new('L',(W,Hh),0);gd=ImageDraw.Draw(g)
for y in range(Hh):
    a=0
    if y<520:a=int(200*(1-y/520))
    if y>1250:a=max(a,int(235*((y-1250)/670)))
    gd.line((0,y,W,y),fill=a)
ovl=Image.new('RGBA',(W,Hh),ROXO+(255,));ovl.putalpha(g);im.alpha_composite(ovl);d=ImageDraw.Draw(im)
logo(im,W//2,210,240)
txt(d,(W/2,1450),'Geladinho,',fnt(BLK,130),BR,'mm',6,ROXO);txt(d,(W/2,1585),'cremoso e',fnt(BLK,130),BR,'mm',6,ROXO);txt(d,(W/2,1720),'irresistível!',fnt(BLKI,140),AM,'mm',6,ROXO)
txt(d,(W/2,1850),IG,fnt(XB,42),BR,'mm');save(im,'story-4-foto.jpg')
# 5 CARDAPIO
im=grad(ROXO,(30,5,60)).convert('RGBA');conf(im,11,50);d=ImageDraw.Draw(im)
txt(d,(W/2,150),'NOSSO',fnt(XB,56),AM,'mm');txt(d,(W/2,265),'CARDÁPIO',fnt(BLK,150),BR,'mm',5,ROXO2)
itens=[('p_g300.jpg','Açaí na garrafa','300 ml','R$ 15,00',(405,0,1075,670)),('p_g500.jpg','Açaí na garrafa','500 ml','R$ 20,00',(60,200,860,1000)),('p_trufado.jpg','Açaí trufado','400 ml · recheado','R$ 30,00',(100,270,860,1030))]
for i,(fn,nm,sub,pr,bx) in enumerate(itens):
    y=420+i*390;box=(60,y,1020,y+350);card(im,box,60,CRE+(255,));ph=ld(fn).crop(bx);ph=ph.resize((300,int(300*ph.height/ph.width)),Image.LANCZOS) if ph.width<ph.height else ph.resize((300,300),Image.LANCZOS)
    ph=cover(ld(fn).crop(bx),290,290);im.alpha_composite(rcrop(ph,40),(90,y+30));d=ImageDraw.Draw(im)
    txt(d,(420,y+110),nm,fnt(BLK,56),ROXO,'lm');txt(d,(420,y+175),sub,fnt(BD,40),(110,70,140),'lm')
    d.rounded_rectangle((420,y+215,740,y+305),45,fill=LAR);txt(d,(580,y+260),pr,fnt(BLK,54),BR,'mm')
txt(d,(W/2,1640),'Delivery todos os dias · 13h às 23h',fnt(XB,40),BR,'mm')
cta(im,1710);save(im,'story-5-cardapio.jpg')
# 6 COMO PEDIR
im=grad((255,196,60),(255,120,30)).convert('RGBA');conf(im,14,55,(ROXO,ROSA,BR,ROXO2));d=ImageDraw.Draw(im)
logo(im,W//2,250,330)
txt(d,(W/2,570),'PEÇA O SEU',fnt(BLK,130),ROXO,'mm');txt(d,(W/2,700),'AGORA!',fnt(BLK,170),BR,'mm',7,ROXO)
for i,(n,t) in enumerate([('1','Toque no link da bio'),('2','Escolha seu açaí'),('3','Finalize o pedido e receba em casa')]):
    y=860+i*170;box=(80,y,1000,y+140);card(im,box,70);d=ImageDraw.Draw(im);d.ellipse((100,y+15,210,y+125),fill=ROXO);txt(d,(155,y+70),n,fnt(BLK,70),AM,'mm');txt(d,(245,y+70),t,fnt(XB,42),ROXO,'lm')
d=ImageDraw.Draw(im);box=(80,1400,1000,1560);shadow(im,box,80,10,18,90);d.rounded_rectangle(box,80,fill=(37,211,102));txt(d,(W/2,1450),'WhatsApp',fnt(BD,36),(4,35,15),'mm');txt(d,(W/2,1510),WA,fnt(BLK,70),(4,35,15),'mm')
txt(d,(W/2,1650),IG,fnt(BLK,56),ROXO,'mm');txt(d,(W/2,1730),'Cachoeiro de Itapemirim · Todos os dias · 13h às 23h',fnt(XB,34),ROXO,'mm');save(im,'story-6-como-pedir.jpg')
