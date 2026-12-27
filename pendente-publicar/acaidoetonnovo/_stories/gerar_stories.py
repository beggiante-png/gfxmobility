# Stories (1080x1920) do Açaí do Eton com as fotos atuais do cardápio. Rodar: python3 gerar_stories.py
import os,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));OUT=H+'/../stories/';os.makedirs(OUT,exist_ok=True)
LOGO=H+'/../alterados/.vercel/output/static/fotos/logo.png'
W,Hh=1080,1920;FD='/usr/share/fonts/opentype/inter/'
def fnt(n,s):return ImageFont.truetype(FD+n,s)
BLK='InterDisplay-Black.otf';BLKI='InterDisplay-BlackItalic.otf';XB='Inter-ExtraBold.otf';BD='Inter-Bold.otf';MD='Inter-Medium.otf'
NEG=(12,8,18);ROX=(52,18,92);ROX2=(92,34,140);OURO=(222,186,100);OURO2=(247,226,160);BR=(255,255,255);CRE=(250,244,232);VERDE=(120,230,90)
WA='(32) 99832-3485';IG='@acaido_eton'
def P(i):return Image.open(H+'/fontes/p%d.jpg'%i).convert('RGB')
def grad(c1,c2):
    g=Image.new('RGB',(1,Hh))
    for y in range(Hh):
        t=y/(Hh-1);g.putpixel((0,y),tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3)))
    return g.resize((W,Hh)).convert('RGBA')
def stars(im,seed,n=90):
    r=random.Random(seed);d=ImageDraw.Draw(im,'RGBA')
    for _ in range(n):
        x=r.randint(0,W);y=r.randint(0,Hh);s=r.randint(3,9);a=r.randint(60,200);d.ellipse((x,y,x+s,y+s),fill=OURO2+(a,))
def shadow(im,box,rad,off=16,blur=26,al=120):
    sh=Image.new('RGBA',im.size,(0,0,0,0));x0,y0,x1,y1=box;ImageDraw.Draw(sh).rounded_rectangle((x0,y0+off,x1,y1+off),rad,fill=(0,0,0,al));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
def card(im,box,rad=56,fill=CRE+(255,),line=None):
    shadow(im,box,rad);d=ImageDraw.Draw(im);d.rounded_rectangle(box,rad,fill=fill,outline=line,width=4 if line else 0)
def txt(d,xy,s,f,fill=BR,anchor='la',stroke=0,sc=(0,0,0)):d.text(xy,s,font=f,fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=sc)
def wrap(d,s,f,maxw):
    out=[];cur=''
    for w in s.split():
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw:cur=t
        else:out.append(cur);cur=w
    out.append(cur);return out
def pill(im,cx,y,s,f,bg=OURO,fg=NEG,px=54,py=26):
    d=ImageDraw.Draw(im);w=d.textlength(s,font=f)+2*px;h=f.size+2*py;box=(cx-w/2,y,cx+w/2,y+h);shadow(im,tuple(map(int,box)),int(h/2),10,16,90);d.rounded_rectangle(box,h/2,fill=bg);d.text((cx,y+h/2),s,font=f,fill=fg,anchor='mm');return y+h
def circ(src,s):
    im=src.resize((s,s),Image.LANCZOS).convert('RGBA');m=Image.new('L',(s*3,s*3),0);ImageDraw.Draw(m).ellipse((0,0,s*3-1,s*3-1),fill=255);m=m.resize((s,s),Image.LANCZOS);im.putalpha(m);return im
def logo(im,cx,cy,s):
    lg=Image.open(LOGO).convert('RGBA').resize((s,s),Image.LANCZOS);ring=Image.new('RGBA',(s+24,s+24),(0,0,0,0));ImageDraw.Draw(ring).ellipse((0,0,s+23,s+23),fill=OURO+(255,))
    sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).ellipse((cx-s//2-12,cy-s//2,cx+s//2+12,cy+s//2+30),fill=(0,0,0,130));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)))
    im.alpha_composite(ring,(cx-s//2-12,cy-s//2-12));im.alpha_composite(lg,(cx-s//2,cy-s//2))
def cover(src,w,h,fx=.5,fy=.5):
    r=max(w/src.width,h/src.height);s=src.resize((int(src.width*r)+1,int(src.height*r)+1),Image.LANCZOS);x=int((s.width-w)*fx);y=int((s.height-h)*fy);return s.crop((x,y,x+w,y+h))
def rcrop(im,r):
    m=Image.new('L',(im.width*2,im.height*2),0);ImageDraw.Draw(m).rounded_rectangle((0,0,im.width*2-1,im.height*2-1),r*2,fill=255);m=m.resize(im.size,Image.LANCZOS);o=im.convert('RGBA');o.putalpha(m);return o
def fade(im,top=520,bot=1150,a1=215,a2=245,col=NEG):
    g=Image.new('L',(W,Hh),0);gd=ImageDraw.Draw(g)
    for y in range(Hh):
        a=0
        if y<top:a=int(a1*(1-y/top))
        if y>bot:a=max(a,int(a2*((y-bot)/(Hh-bot))))
        gd.line((0,y,W,y),fill=a)
    o=Image.new('RGBA',(W,Hh),col+(255,));o.putalpha(g);im.alpha_composite(o)
def footer(im,y=1760,c=OURO2):
    d=ImageDraw.Draw(im);txt(d,(W/2,y),'Delivery grátis · todos os dias das 13h às 21h',fnt(XB,36),c,'mm');txt(d,(W/2,y+58),IG+' · WhatsApp '+WA,fnt(MD,34),BR,'mm')
def cta(im,y,s='PEÇA PELO LINK DA BIO'):return pill(im,W//2,y,s,fnt(BLK,48))
def save(im,n):im.convert('RGB').save(OUT+n,quality=94,optimize=True);print(n)
# 1 CAPA
im=cover(P(2),W,Hh,.5,.5).filter(ImageFilter.UnsharpMask(2,70,2)).convert('RGBA');fade(im,640,1000,215,250,(14,8,30));d=ImageDraw.Draw(im);stars(im,2,60)
logo(im,W//2,300,380);d=ImageDraw.Draw(im)
txt(d,(W/2,1190),'PICOLÉ · AÇAÍ · SORVETE',fnt(XB,40),OURO2,'mm')
txt(d,(W/2,1300),'Cremoso, geladinho',fnt(BLK,92),BR,'mm',5,(20,8,40));txt(d,(W/2,1405),'e com entrega rápida!',fnt(BLKI,92),OURO,'mm',5,(20,8,40))
cta(im,1520);footer(im,1740);save(im,'story-1-capa.jpg')
# 2 GARRAFINHAS
im=grad(ROX2,NEG);stars(im,4);d=ImageDraw.Draw(im)
logo(im,W//2,190,230);d=ImageDraw.Draw(im)
txt(d,(W/2,395),'AÇAÍ NA',fnt(BLK,100),BR,'mm',4,ROX);txt(d,(W/2,505),'GARRAFINHA',fnt(BLK,128),OURO,'mm',5,ROX)
for k,(i,nm,pr,cr) in enumerate([(0,'300 ml','14',(.6,.5)),(1,'500 ml','18',(.5,.5))]):
    x0=70+k*500;card(im,(x0,610,x0+440,1330),60);b=cover(P(i),400,560,cr[0],cr[1]);im.alpha_composite(rcrop(b,38),(x0+20,630));d=ImageDraw.Draw(im)
    txt(d,(x0+220,1222),nm,fnt(XB,50),NEG,'mm');d.rounded_rectangle((x0+60,1250,x0+380,1318),34,fill=OURO);txt(d,(x0+220,1284),'R$ '+pr+',00',fnt(BLK,50),NEG,'mm')
txt(d,(W/2,1400),'Escolha o sabor',fnt(BLKI,56),OURO2,'mm')
sab=['Maracujá','Morango','Nutella','Leite condensado','Ovomaltine','Ninho','Paçoca']
x=70;y=1450;f=fnt(XB,34)
for s in sab:
    w=d.textlength(s,font=f)+50
    if x+w>W-70:x=70;y+=72
    d.rounded_rectangle((x,y,x+w,y+60),30,fill=(255,255,255,235) if False else BR);txt(d,(x+w/2,y+30),s,f,ROX,'mm');x+=w+14
txt(d,(W/2,1690),'Também temos casadinhos mousse com 2 sabores',fnt(BD,36),BR,'mm')
cta(im,1745);save(im,'story-2-garrafinhas.jpg')
# 3 COPO
im=grad((30,12,50),NEG);stars(im,6);d=ImageDraw.Draw(im)
txt(d,(W/2,130),'MONTE DO SEU JEITO',fnt(XB,44),OURO2,'mm');txt(d,(W/2,250),'AÇAÍ NO COPO',fnt(BLK,130),BR,'mm',5,ROX)
card(im,(70,360,1010,1000),70,CRE+(255,));im.alpha_composite(rcrop(cover(P(3),900,600,.55,.35),52),(90,380));d=ImageDraw.Draw(im)
tam=[('300 ml','14'),('400 ml','16'),('500 ml','18'),('700 ml','24'),('1 litro','34')]
for i,(t,pr) in enumerate(tam):
    x=70+i*190;box=(x,1060,x+170,1300);shadow(im,box,36,8,14,80);d=ImageDraw.Draw(im);d.rounded_rectangle(box,36,fill=CRE);txt(d,(x+85,1115),t,fnt(XB,32),ROX,'mm');d.rounded_rectangle((x+14,1160,x+156,1270),30,fill=OURO);txt(d,(x+85,1190),'R$',fnt(BD,28),NEG,'mm');txt(d,(x+85,1236),pr,fnt(BLK,56),NEG,'mm')
txt(d,(W/2,1380),'Escolha as frutas e os complementos',fnt(BD,42),BR,'mm');txt(d,(W/2,1440),'à vontade!',fnt(BLKI,52),OURO,'mm')
txt(d,(W/2,1510),'Nutella: adicional de R$ 2,00',fnt(MD,34),OURO2,'mm')
cta(im,1590);footer(im,1790);save(im,'story-3-copo.jpg')
# 4 PICOLE
im=grad(OURO,(176,130,50));stars(im,8,60);d=ImageDraw.Draw(im)
logo(im,W//2,200,240);d=ImageDraw.Draw(im)
txt(d,(W/2,420),'PICOLÉ',fnt(BLK,170),NEG,'mm');txt(d,(W/2,550),'SÓ R$ 2,00',fnt(BLK,110),BR,'mm',6,NEG)
pw=cover(P(7),520,920,.5,.5);card(im,(70,640,630,1620),50,NEG+(255,),OURO2);im.alpha_composite(rcrop(pw,36),(90,670))
d=ImageDraw.Draw(im);txt(d,(850,700),'Sabores',fnt(BLK,56),NEG,'mm')
for i,s in enumerate(['Maracolate','Quinder','Leite condensado','Brigadeiro','Macaco louco']):
    y=780+i*150;box=(670,y,1010,y+120);shadow(im,box,40,8,12,80);d=ImageDraw.Draw(im);d.rounded_rectangle(box,40,fill=NEG);txt(d,(840,y+60),s,fnt(XB,34),OURO2,'mm')
cta(im,1680,'PEÇA PELO LINK DA BIO');txt(ImageDraw.Draw(im),(W/2,1840),IG+' · WhatsApp '+WA,fnt(XB,34),NEG,'mm');save(im,'story-4-picole.jpg')
# 5 FOTO
im=cover(P(1),W,Hh,.5,.55).filter(ImageFilter.UnsharpMask(2,80,2)).convert('RGBA');fade(im,420,1280,200,245,(14,8,30));d=ImageDraw.Draw(im);stars(im,10,40)
logo(im,W//2,210,240);d=ImageDraw.Draw(im)
txt(d,(W/2,1480),'Capricho em',fnt(BLK,120),BR,'mm',6,(20,8,40));txt(d,(W/2,1610),'cada garrafinha!',fnt(BLKI,120),OURO,'mm',6,(20,8,40))
txt(d,(W/2,1760),'Casadinho mousse com 2 sabores',fnt(XB,44),OURO2,'mm');txt(d,(W/2,1830),IG,fnt(MD,38),BR,'mm');save(im,'story-5-foto.jpg')
# 6 PEDIR
im=grad(ROX2,NEG);stars(im,14,100);d=ImageDraw.Draw(im)
logo(im,W//2,260,340);d=ImageDraw.Draw(im)
txt(d,(W/2,580),'PEÇA O SEU',fnt(BLK,120),BR,'mm',5,ROX);txt(d,(W/2,710),'AGORA!',fnt(BLK,170),OURO,'mm',6,ROX)
card(im,(80,830,1000,1010),70,OURO+(255,));d=ImageDraw.Draw(im);txt(d,(W/2,885),'DELIVERY GRÁTIS',fnt(BLK,74),NEG,'mm');txt(d,(W/2,962),'todos os dias das 13h às 21h',fnt(XB,42),NEG,'mm')
for i,t in enumerate(['Toque no link da bio','Escolha seu açaí ou picolé','Finalize e receba em casa']):
    y=1070+i*150;card(im,(80,y,1000,y+124),62);d=ImageDraw.Draw(im);d.ellipse((96,y+12,196,y+112),fill=ROX);txt(d,(146,y+62),str(i+1),fnt(BLK,62),OURO,'mm');txt(d,(230,y+62),t,fnt(XB,42),ROX,'lm')
box=(80,1540,1000,1700);shadow(im,box,80,10,18,90);d=ImageDraw.Draw(im);d.rounded_rectangle(box,80,fill=(37,211,102));txt(d,(W/2,1588),'WhatsApp',fnt(BD,34),(4,35,15),'mm');txt(d,(W/2,1648),WA,fnt(BLK,68),(4,35,15),'mm')
txt(d,(W/2,1780),IG,fnt(BLK,54),OURO2,'mm');save(im,'story-6-como-pedir.jpg')
# 7 ESTAMOS ABERTOS
im=cover(P(2),W,Hh,.5,.5).filter(ImageFilter.UnsharpMask(2,70,2)).convert('RGBA');fade(im,700,900,225,250,(14,8,30));stars(im,21,60)
logo(im,W//2,260,340);d=ImageDraw.Draw(im)
txt(d,(W/2,1040),'ESTAMOS',fnt(BLK,130),BR,'mm',6,(20,8,40));txt(d,(W/2,1190),'ABERTOS!',fnt(BLK,190),OURO,'mm',7,(20,8,40))
txt(d,(W/2,1340),'Hoje das 13h às 21h',fnt(XB,56),OURO2,'mm')
cta(im,1440,'PEÇA PELO LINK DA BIO');footer(im,1740);save(im,'story-7-estamos-abertos.jpg')
# 8 ESTAMOS ENCERRANDO
im=grad((30,12,50),NEG);stars(im,22,110);d=ImageDraw.Draw(im)
logo(im,W//2,330,420);d=ImageDraw.Draw(im)
txt(d,(W/2,720),'ESTAMOS',fnt(BLK,120),BR,'mm',5,ROX);txt(d,(W/2,870),'ENCERRANDO',fnt(BLK,150),OURO,'mm',6,ROX);txt(d,(W/2,1000),'por hoje!',fnt(BLKI,100),BR,'mm',5,ROX)
pill(im,W//2,1100,'Obrigado pela preferência!',fnt(BLK,52))
card(im,(110,1280,970,1480),60);d=ImageDraw.Draw(im)
txt(d,(W/2,1345),'Amanhã voltamos às 13h!',fnt(BLK,58),ROX,'mm');txt(d,(W/2,1425),'Açaí, picolé e sorvete com carinho',fnt(BD,38),NEG,'mm')
txt(d,(W/2,1780),IG+' · WhatsApp '+WA,fnt(MD,34),BR,'mm');save(im,'story-8-estamos-encerrando.jpg')
# 9 JÁ FEZ SEU PEDIDO HOJE
im=grad(ROX2,NEG);stars(im,23,100);d=ImageDraw.Draw(im)
txt(d,(W/2,190),'JÁ FEZ O SEU',fnt(BLK,100),BR,'mm',5,ROX);txt(d,(W/2,320),'PEDIDO HOJE?',fnt(BLK,130),OURO,'mm',6,ROX)
txt(d,(W/2,430),'açaí gelado, picolé ou casadinho',fnt(XB,42),OURO2,'mm')
for k,(i,fx,fy) in enumerate([(1,.5,.5),(3,.55,.4),(2,.5,.5)]):
    x0=60+k*320;card(im,(x0,520,x0+300,1000),50);im.alpha_composite(rcrop(cover(P(i),270,450,fx,fy),36),(x0+15,535))
d=ImageDraw.Draw(im)
card(im,(80,1090,1000,1280),70,OURO+(255,));d=ImageDraw.Draw(im);txt(d,(W/2,1150),'DELIVERY GRÁTIS',fnt(BLK,76),NEG,'mm');txt(d,(W/2,1228),'todos os dias das 13h às 21h',fnt(XB,42),NEG,'mm')
cta(im,1380,'PEÇA PELO LINK DA BIO');txt(ImageDraw.Draw(im),(W/2,1640),'WhatsApp '+WA,fnt(BLK,58),BR,'mm');txt(ImageDraw.Draw(im),(W/2,1730),IG,fnt(BLK,54),OURO2,'mm');save(im,'story-9-ja-fez-seu-pedido.jpg')
