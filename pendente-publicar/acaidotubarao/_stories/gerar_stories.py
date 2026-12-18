# Stories (1080x1920) do Açaí do Tubarão: novas garrafas de 400 ml. Rodar: python3 gerar_stories.py
import os,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));OUT=H+'/../stories/';os.makedirs(OUT,exist_ok=True)
W,Hh=1080,1920;FD='/usr/share/fonts/opentype/inter/'
def fnt(n,s):return ImageFont.truetype(FD+n,s)
BLK='InterDisplay-Black.otf';BLKI='InterDisplay-BlackItalic.otf';XB='Inter-ExtraBold.otf';BD='Inter-Bold.otf';MD='Inter-Medium.otf'
ROX=(70,14,128);ROX2=(120,30,190);NEG=(16,4,34);AM=(255,214,10);AZ=(40,150,255);BR=(255,255,255);ROSA=(255,70,170)
WA='(69) 99390-6216';IG='@acaidotubarao01'
def grad(c1,c2):
    g=Image.new('RGB',(1,Hh))
    for y in range(Hh):
        t=y/(Hh-1);g.putpixel((0,y),tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3)))
    return g.resize((W,Hh)).convert('RGBA')
def splash(im,seed,n=80):
    r=random.Random(seed);d=ImageDraw.Draw(im,'RGBA')
    for _ in range(n):
        x=r.randint(0,W);y=r.randint(0,Hh);s=r.randint(8,30);c=r.choice([ROX2,(170,70,255),AZ,AM,ROSA]);d.ellipse((x,y,x+s,y+s),fill=c+(r.randint(60,150),))
def glow(im,box,col,rad=60,blur=50,al=170):
    g=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(g).rounded_rectangle(box,rad,fill=col+(al,));im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))
def shadow(im,box,rad,off=14,blur=22,al=130):
    sh=Image.new('RGBA',im.size,(0,0,0,0));x0,y0,x1,y1=box;ImageDraw.Draw(sh).rounded_rectangle((x0,y0+off,x1,y1+off),rad,fill=(0,0,0,al));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
def txt(d,xy,s,f,fill=BR,anchor='la',stroke=0,sc=(0,0,0)):d.text(xy,s,font=f,fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=sc)
def rcrop(im,r):
    m=Image.new('L',(im.width*2,im.height*2),0);ImageDraw.Draw(m).rounded_rectangle((0,0,im.width*2-1,im.height*2-1),r*2,fill=255);m=m.resize(im.size,Image.LANCZOS);o=im.convert('RGBA');o.putalpha(m);return o
TUB=Image.open(H+'/fontes/tubarao.jpg').convert('RGB').crop((620,0,1010,330))
def shark(im,cx,cy,w,rot=0):
    h=int(w*330/390);s=TUB.resize((w,h),Image.LANCZOS);o=rcrop(s,int(w*.12))
    pad=40;fr=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0));ImageDraw.Draw(fr).rounded_rectangle((0,0,w+2*pad-1,h+2*pad-1),int(w*.12)+pad,fill=AM+(255,));fr.alpha_composite(o,(pad,pad))
    fr=fr.rotate(rot,expand=1,resample=Image.BICUBIC);x=cx-fr.width//2;y=cy-fr.height//2
    sh=Image.new('RGBA',im.size,(0,0,0,0));sh.alpha_composite(Image.new('RGBA',fr.size,(0,0,0,150)),(x+10,y+22));sh.putalpha(Image.composite(sh.split()[3],Image.new('L',im.size,0),Image.new('L',im.size,255)))
    glow(im,(x,y,x+fr.width,y+fr.height),AZ,60,60,140);im.alpha_composite(fr,(x,y))
def pill(im,cx,y,s,f,bg=AM,fg=NEG,px=54,py=26):
    d=ImageDraw.Draw(im);w=d.textlength(s,font=f)+2*px;h=f.size+2*py;box=(cx-w/2,y,cx+w/2,y+h);shadow(im,tuple(map(int,box)),int(h/2),10,16,90);d.rounded_rectangle(box,h/2,fill=bg);d.text((cx,y+h/2),s,font=f,fill=fg,anchor='mm');return y+h
def linkarea(im,y,label='TOQUE NO LINK E PEÇA'):
    d=ImageDraw.Draw(im);txt(d,(W/2,y),label,fnt(BLK,44),AM,'mm',3,NEG)
    for dx in (-1,1):d.polygon([(W/2+dx*240-28,y+50),(W/2+dx*240+28,y+50),(W/2+dx*240,y+88)],fill=AM)
    box=(160,y+110,920,y+250);glow(im,box,BR,70,28,110);shadow(im,box,70,10,18,100);d=ImageDraw.Draw(im);d.rounded_rectangle(box,70,fill=BR)
    return y+250
def footer(im,y=1760):
    d=ImageDraw.Draw(im);txt(d,(W/2,y),'Porto Velho · Todos os dias · 13h30 às 20h30',fnt(XB,36),BR,'mm');txt(d,(W/2,y+58),IG+' · WhatsApp '+WA,fnt(MD,34),(210,190,255),'mm')
def save(im,n):im.convert('RGB').save(OUT+n,quality=94,optimize=True);print(n)
def base(seed):
    im=grad(ROX2,NEG);splash(im,seed);return im
# 1 NOVIDADE
im=base(1);d=ImageDraw.Draw(im)
txt(d,(W/2,120),'NOVIDADE NO TUBARÃO!',fnt(BLK,62),AM,'mm',4,NEG)
shark(im,W//2,500,600,-3);d=ImageDraw.Draw(im)
txt(d,(W/2,890),'CHEGARAM AS',fnt(BLK,84),BR,'mm',5,ROX);txt(d,(W/2,1005),'GARRAFAS DE',fnt(BLK,100),BR,'mm',5,ROX)
txt(d,(W/2,1210),'400 ml',fnt(BLK,300),AM,'mm',12,NEG)
txt(d,(W/2,1385),'mais açaí pra você matar a fome!',fnt(BLKI,48),BR,'mm',3,ROX)
linkarea(im,1460,'PEÇA PELO LINK');footer(im,1790);save(im,'story-1-novidade-400ml.jpg')
# 2 PREÇO E SABORES
im=base(2);d=ImageDraw.Draw(im)
lg=Image.open(H+'/fontes/logo.png').convert('RGBA').resize((230,230),Image.LANCZOS);m=Image.new('L',(690,690),0);ImageDraw.Draw(m).ellipse((0,0,689,689),fill=255);lg.putalpha(m.resize((230,230),Image.LANCZOS))
ring=Image.new('RGBA',(254,254),(0,0,0,0));ImageDraw.Draw(ring).ellipse((0,0,253,253),fill=AM+(255,));im.alpha_composite(ring,(W//2-127,50));im.alpha_composite(lg,(W//2-115,62));d=ImageDraw.Draw(im)
txt(d,(W/2,350),'AGORA TEM',fnt(BLK,70),BR,'mm',5,ROX);txt(d,(W/2,480),'400 ml!',fnt(BLK,170),AM,'mm',8,NEG)
card=(90,590,990,900);shadow(im,card,70);d=ImageDraw.Draw(im);d.rounded_rectangle(card,70,fill=BR)
txt(d,(W/2,665),'GARRAFA DE 400 ml',fnt(XB,48),ROX,'mm');txt(d,(W/2,795),'R$ 20,00',fnt(BLK,150),ROX2,'mm')
txt(d,(W/2,950),'SABORES',fnt(BLK,54),AM,'mm',3,NEG)
for i,(t,c) in enumerate([('Nutella com ninho',(120,60,30)),('Nutella com morango',ROSA),('Ninho com morango',(170,140,255))]):
    y=1005+i*125;box=(110,y,970,y+102);shadow(im,box,51,8,14,90);d=ImageDraw.Draw(im);d.rounded_rectangle(box,51,fill=(30,10,60));d.ellipse((138,y+17,206,y+85),fill=c);txt(d,(236,y+51),t,fnt(XB,48),BR,'lm')
linkarea(im,1480,'PEÇA PELO LINK');footer(im,1800);save(im,'story-2-preco-sabores.jpg')
# 3 COMBO
im=grad((255,196,0),(255,110,0));splash(im,3,50);d=ImageDraw.Draw(im)
txt(d,(W/2,140),'COMBO DO TUBARÃO',fnt(BLK,76),NEG,'mm')
txt(d,(W/2,300),'2 GARRAFAS',fnt(BLK,150),NEG,'mm');txt(d,(W/2,440),'DE 400 ml',fnt(BLK,150),BR,'mm',8,NEG)
txt(d,(W/2,600),'por apenas',fnt(BLKI,60),NEG,'mm');txt(d,(W/2,780),'R$ 40,00',fnt(BLK,220),ROX,'mm',9,BR)
pill(im,W//2,910,'TAXA GRÁTIS ATÉ 5 KM',fnt(BLK,56),NEG,AM)
shark(im,W//2,1225,380,2);d=ImageDraw.Draw(im)
linkarea(im,1530,'PEÇA PELO LINK');footer_y=1860;txt(ImageDraw.Draw(im),(W/2,footer_y),'Porto Velho · 13h30 às 20h30 · '+IG,fnt(XB,34),NEG,'mm');save(im,'story-3-combo.jpg')
# 4 ESCOLHA O TAMANHO
im=base(4);d=ImageDraw.Draw(im)
txt(d,(W/2,150),'ESCOLHA O SEU',fnt(BLK,80),BR,'mm',5,ROX);txt(d,(W/2,265),'TAMANHO',fnt(BLK,130),AM,'mm',6,NEG)
for k,(ml,pr,tag) in enumerate([('300','15',''),('400','20','NOVO!')]):
    y=420+k*480;box=(100,y,980,y+430);shadow(im,box,80);d=ImageDraw.Draw(im);d.rounded_rectangle(box,80,fill=BR if k==0 else AM)
    txt(d,(330,y+215),ml,fnt(BLK,230),ROX,'mm');txt(d,(330,y+360),'ml',fnt(BLK,70),ROX,'mm')
    txt(d,(740,y+150),'R$',fnt(BLK,64),NEG,'mm');txt(d,(740,y+270),pr+',00',fnt(BLK,130),NEG,'mm')
    if tag:
        tb=(720,y-34,960,y+50);d.rounded_rectangle(tb,42,fill=ROSA);txt(d,(840,y+8),tag,fnt(BLK,48),BR,'mm')
linkarea(im,1400,'PEÇA PELO LINK');footer(im,1770);save(im,'story-4-tamanhos.jpg')
# 5 PEÇA AGORA
im=base(5);d=ImageDraw.Draw(im)
lg=Image.open(H+'/fontes/logo.png').convert('RGBA').resize((330,330),Image.LANCZOS);m=Image.new('L',(990,990),0);ImageDraw.Draw(m).ellipse((0,0,989,989),fill=255);lg.putalpha(m.resize((330,330),Image.LANCZOS))
ring=Image.new('RGBA',(366,366),(0,0,0,0));ImageDraw.Draw(ring).ellipse((0,0,365,365),fill=AM+(255,));glow(im,(W//2-180,100,W//2+180,460),AZ,180,50,150);im.alpha_composite(ring,(W//2-183,100));im.alpha_composite(lg,(W//2-165,118))
d=ImageDraw.Draw(im);txt(d,(W/2,560),'GARRAFA DE 400 ml',fnt(BLK,80),BR,'mm',5,ROX);txt(d,(W/2,670),'JÁ DISPONÍVEL!',fnt(BLK,100),AM,'mm',6,NEG)
for i,t in enumerate(['Toque no link abaixo','Escolha o seu sabor','Receba geladinho em casa']):
    y=790+i*140;box=(100,y,980,y+112);shadow(im,box,56,8,14,90);d=ImageDraw.Draw(im);d.rounded_rectangle(box,56,fill=BR);d.ellipse((116,y+12,204,y+100),fill=ROX);txt(d,(160,y+56),str(i+1),fnt(BLK,56),AM,'mm');txt(d,(240,y+56),t,fnt(XB,46),ROX,'lm')
linkarea(im,1290,'COLE O LINK AQUI');footer(im,1740);save(im,'story-5-peca-agora.jpg')
