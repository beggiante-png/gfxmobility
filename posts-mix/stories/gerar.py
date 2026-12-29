# Stories 1080x1920 do Açaí Mix. Rodar: python3 gerar.py
# Fotos: fotos/ = fotos quadradas do cardápio do site, topo.jpg = banner, logo.png
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os,math,random,json
H=os.path.dirname(os.path.abspath(__file__));FO=H+'/fotos/'
W,HH=1080,1920
INTER='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def F(s,w='ExtraBold'):return ImageFont.truetype(INTER%w,s)
YEL=(255,214,0);WH=(255,255,255);RED=(160,90,30);GRN=(70,20,120);GOLD=(255,200,60);PINK=(255,120,190)

def shadow(im,xy,r,off=16,blur=18,a=130):
    sh=Image.new('RGBA',(W,HH),(0,0,0,0));x0,y0,x1,y1=xy;ImageDraw.Draw(sh).rounded_rectangle((x0,y0+off,x1,y1+off),r,fill=(0,0,0,a));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
def txt(im,s,cx,y,size,fill=WH,w='ExtraBold',sh=True):
    f=F(size,w);d=ImageDraw.Draw(im);bb=d.textbbox((0,0),s,font=f);x=cx-(bb[2]-bb[0])/2-bb[0]
    if sh:d.text((x+3,y+5),s,font=f,fill=(0,0,0,110))
    d.text((x,y),s,font=f,fill=fill);return y+(bb[3]-bb[1])+bb[1]
def pill(im,cx,y,s,size,bgc,fg=WH,px=44,py=22):
    f=F(size);d=ImageDraw.Draw(im);bb=d.textbbox((0,0),s,font=f);w=bb[2]-bb[0]+2*px;h=bb[3]-bb[1]+2*py
    shadow(im,(cx-w/2,y,cx+w/2,y+h),h//2,8,10,110);d=ImageDraw.Draw(im);d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),h//2,fill=bgc)
    d.text((cx-(bb[2]-bb[0])/2-bb[0],y+py-bb[1]+2),s,font=f,fill=fg);return y+h
def photo(name,box,crop=None):
    im=Image.open(FO+name).convert('RGB')
    if crop:im=im.crop(crop)
    w,h=box;s=max(w/im.width,h/im.height);im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x,y=(im.width-w)//2,(im.height-h)//2;return im.crop((x,y,x+w,y+h))
def card(im,x,y,w,h,name,crop=None,r=44,border=WH,bw=10):
    shadow(im,(x,y,x+w,y+h),r);ph=photo(name,(w,h),crop).convert('RGBA');m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,fill=255)
    d=ImageDraw.Draw(im);d.rounded_rectangle((x-bw,y-bw,x+w+bw,y+h+bw),r+bw,fill=border);im.paste(ph,(x,y),m)
def logo(im,cx,y,s=170):
    L=Image.open(FO+'logo.png').convert('RGBA').resize((s,s),Image.LANCZOS);im.alpha_composite(L,(int(cx-s/2),int(y)))
def arrow(im,cx,y0,y1,c=YEL):
    d=ImageDraw.Draw(im);d.line((cx,y0,cx,y1-10),fill=c,width=14);d.polygon([(cx-34,y1-40),(cx+34,y1-40),(cx,y1+10)],fill=c)
def save(im,n):im.convert('RGB').save(H+'/'+n,quality=92,optimize=True);print(n)


TEAL=(125,52,160);TEAL2=(255,214,0);OR=(238,150,230);CH=(26,8,38);CRE=(255,255,255);GOLD=(255,214,0)
def bg3(seed=0):
    im=Image.new('RGB',(W,HH));d=ImageDraw.Draw(im)
    for y in range(HH):
        k=y/HH;d.line((0,y,W,y),fill=(int(92-46*k),int(18-6*k),int(130-62*k)))
    im=im.convert('RGBA');ov=Image.new('RGBA',(W,HH),(0,0,0,0));o=ImageDraw.Draw(ov);r=random.Random(seed)
    for _ in range(14):
        x,y,s_=r.randint(0,W),r.randint(0,HH),r.randint(40,130);c=r.choice([GOLD,(190,90,220),(255,255,255)]);o.ellipse((x-s_,y-s_,x+s_,y+s_),fill=c+(r.randint(14,32),))
    ov=ov.filter(ImageFilter.GaussianBlur(10));im=Image.alpha_composite(im,ov)
    d=ImageDraw.Draw(im);d.rounded_rectangle((26,26,W-26,HH-26),46,outline=GOLD+(160,),width=4);d.rounded_rectangle((40,40,W-40,HH-40),38,outline=GOLD+(60,),width=2)
    return im
LINK='COLE O LINK AQUI'
def sticker_slot(im,cy,label=LINK,h=150,w=760):
    d=ImageDraw.Draw(im);x0,x1=(W-w)//2,(W+w)//2
    shadow(im,(x0,cy-h//2,x1,cy+h//2),h//2,8,12,90);d=ImageDraw.Draw(im)
    d.rounded_rectangle((x0,cy-h//2,x1,cy+h//2),h//2,fill=(255,255,255,240))
    pr=h//2-14;box=(x0+14,cy-h//2+14,x1-14,cy+h//2-14)
    for x in range(box[0]+pr,box[2]-pr,44):
        d.line((x,box[1],min(x+22,box[2]-pr),box[1]),fill=TEAL,width=5);d.line((x,box[3],min(x+22,box[2]-pr),box[3]),fill=TEAL,width=5)
    d.arc((box[0],box[1],box[0]+2*pr,box[3]),90,270,fill=TEAL,width=5);d.arc((box[2]-2*pr,box[1],box[2],box[3]),270,90,fill=TEAL,width=5)
    f=F(46);bb=d.textbbox((0,0),label,font=f);d.text((W/2-(bb[2]-bb[0])/2-bb[0],cy-(bb[3]-bb[1])/2-bb[1]),label,font=f,fill=(95,30,125))
def foot(im,y=1850):txt(im,'@rj.acaimix  ·  WhatsApp (21) 97699-7448',W/2,y,32,WH,'SemiBold',False)
def tall(im,name,x,y,w,h,r=36,border=WH,bw=7):card(im,x,y,w,h,name,None,r,border,bw)
def banner(im,y):
    b=Image.open(FO+'topo-v1.jpg').convert('RGB');w=940;h=int(b.height*w/b.width);b=b.resize((w,h),Image.LANCZOS)
    shadow(im,(70,y,70+w,y+h),40,12,16,110);m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),40,fill=255)
    d=ImageDraw.Draw(im);d.rounded_rectangle((60,y-10,70+w+10,y+h+10),48,fill=GOLD);im.paste(b,(70,y),m);return y+h
def lg(im,cx,y,s):
    L=Image.open(FO+'logo.png').convert('RGBA').resize((s,s),Image.LANCZOS);im.alpha_composite(L,(int(cx-s/2),int(y)))
PH=lambda k:'p_%s-v1.jpg'%k
NOMES=[('natural-300','Natural','R$ 15,00'),('condensado-300','Leite condensado','R$ 16,00'),('maracuja-300','Mousse de maracujá','R$ 16,00'),('morango-300','Mousse de morango','R$ 16,00'),('oreo-300','Oreo','R$ 17,00')]

# 1 — agora temos cardápio digital
im=bg3(1);y=txt(im,'AGORA TEMOS',W/2,230,84,GOLD);y=txt(im,'CARDÁPIO',W/2,y+4,140,WH);y=txt(im,'DIGITAL!',W/2,y,160,GOLD)
y=banner(im,y+60);y=pill(im,W/2,y+70,'Acesse pelo link da bio',50,TEAL);arrow(im,W/2,y+12,y+90);sticker_slot(im,y+190)
foot(im);save(im,'story-1-cardapio-digital.jpg')
# 2 — sabor que refresca
im=bg3(2);lg(im,W/2,150,340);y=txt(im,'SABOR QUE',W/2,520,100,WH);y=txt(im,'REFRESCA!',W/2,y,150,GOLD);y=txt(im,'açaí na garrafa de 300 ml',W/2,y+10,46,WH,'SemiBold')
for i,k in enumerate(['morango-300','oreo-300','maracuja-300']):tall(im,PH(k),50+i*340,y+50,310,560)
y=y+50+560+50;y=pill(im,W/2,y,'Peça pelo link da bio',50,TEAL);arrow(im,W/2,y+12,y+90);sticker_slot(im,y+190,LINK,130,720)
foot(im);save(im,'story-2-sabor-que-refresca.jpg')
# 3 — todos os sabores, com preços
im=bg3(3);y=txt(im,'AÇAÍ NA GARRAFA',W/2,230,92,GOLD);y=pill(im,W/2,y+12,'garrafa de 300 ml',54,TEAL)
pos=[(50,0),(390,0),(730,0),(220,1),(560,1)]
for (k,n,pr),(x,r) in zip(NOMES,pos):
    yy=y+40+r*610;tall(im,PH(k),x,yy,310,470);txt(im,n,x+155,yy+486,27,WH,'ExtraBold');pill(im,x+155,yy+528,pr,36,GOLD,CH,22,10)
foot(im);save(im,'story-3-todos-os-sabores.jpg')
# 4 — mousse de morango (destaque)
im=bg3(4);y=txt(im,'AÇAÍ COM',W/2,230,100,WH);y=txt(im,'MOUSSE DE MORANGO',W/2,y,72,GOLD)
tall(im,PH('morango-300'),230,y+40,620,1060,60,GOLD,10);y=y+40+1060+40
y=pill(im,W/2,y,'300 ml · R$ 16,00',64,TEAL)
foot(im);save(im,'story-4-mousse-de-morango.jpg')
# 5 — mousse de maracujá
im=bg3(5);y=txt(im,'AÇAÍ COM',W/2,230,100,WH);y=txt(im,'MOUSSE DE MARACUJÁ',W/2,y,68,GOLD)
tall(im,PH('maracuja-300'),230,y+40,620,1060,60,GOLD,10);y=y+40+1060+40
y=pill(im,W/2,y,'300 ml · R$ 16,00',64,TEAL)
foot(im);save(im,'story-5-mousse-de-maracuja.jpg')
# 6 — natural e oreo
im=bg3(6);y=txt(im,'DO CLÁSSICO',W/2,230,100,WH);y=txt(im,'AO OREO',W/2,y,150,GOLD)
tall(im,PH('natural-300'),60,y+50,450,790,50,GOLD,9);tall(im,PH('oreo-300'),570,y+50,450,790,50,GOLD,9)
txt(im,'Natural',285,y+860,48,WH);txt(im,'com Oreo',795,y+860,48,WH);pill(im,285,y+930,'R$ 15,00',44,GOLD,CH,26,12);pill(im,795,y+930,'R$ 17,00',44,GOLD,CH,26,12)
y=y+50+790+210;y=pill(im,W/2,y,'Peça pelo link da bio',50,TEAL)
foot(im);save(im,'story-6-natural-e-oreo.jpg')
# 7 — estamos abertos
im=bg3(7);y=txt(im,'ESTAMOS',W/2,280,120,WH);y=txt(im,'ABERTOS!',W/2,y,190,GOLD)
lg(im,W/2,y+30,500);y=y+30+500+40;y=txt(im,'todos os dias, das 13h às 22h',W/2,y,48,WH,'SemiBold')
y=pill(im,W/2,y+40,'Delivery · Anchieta - RJ',50,TEAL);y=pill(im,W/2,y+30,'Peça pelo link da bio',48,GOLD,CH);sticker_slot(im,y+130,LINK,120,700)
foot(im);save(im,'story-7-estamos-abertos.jpg')
# 8 — estamos encerrando
im=bg3(8);y=txt(im,'ESTAMOS',W/2,300,110,WH);y=txt(im,'ENCERRANDO',W/2,y,125,GOLD);y=txt(im,'por hoje!',W/2,y,100,WH)
y=pill(im,W/2,y+30,'Obrigado pela preferência!',50,TEAL)
lg(im,W/2,y+40,520);yy=y+40+520+50
shadow(im,(110,yy,970,yy+200),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((110,yy,970,yy+200),50,fill=(255,255,255,240))
for t_,sz,fw,dy,col in (('Amanhã voltamos às 13h!',60,'ExtraBold',32,(95,30,125)),('Açaí gelado, cremoso e cheio de sabor',34,'SemiBold',120,(120,80,130))):
    f_=F(sz,fw);d.text((W/2-d.textlength(t_,font=f_)/2,yy+dy),t_,font=f_,fill=col)
foot(im);save(im,'story-8-estamos-encerrando.jpg')
# 9 — já fez o pedido
im=bg3(9);y=txt(im,'JÁ FEZ O SEU',W/2,260,100,WH);y=txt(im,'PEDIDO HOJE?',W/2,y,120,GOLD);y=txt(im,'açaí gelado na garrafinha',W/2,y+10,44,WH,'SemiBold')
for i,k in enumerate(['morango-300','natural-300','maracuja-300']):tall(im,PH(k),50+i*340,y+50,310,560)
y=y+50+560+50;y=pill(im,W/2,y,'Peça pelo link da bio',54,TEAL);arrow(im,W/2,y+12,y+85);sticker_slot(im,y+185,LINK,130,720)
foot(im);save(im,'story-9-ja-fez-seu-pedido.jpg')
# 10 — como pedir
im=bg3(10);y=txt(im,'COMO PEDIR',W/2,260,130,GOLD);y=txt(im,'é fácil e rapidinho',W/2,y,48,WH,'SemiBold');yy=y+60
def caixa(im,y,h,x0=70,x1=1010):
    shadow(im,(x0,y,x1,y+h),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((x0,y,x1,y+h),50,fill=(255,255,255,240));return d
for n_,(a,b_) in enumerate([('Acesse o link da bio','Cardápio digital sempre atualizado'),('Escolha o seu sabor','Garrafa de 300 ml, de R$ 15 a R$ 17'),('Envie pelo WhatsApp','Seu pedido chega prontinho pra gente')]):
    d=caixa(im,yy,170);d.ellipse((100,yy+25,220,yy+145),fill=TEAL);f1=F(70);d.text((160-d.textlength(str(n_+1),font=f1)/2,yy+38),str(n_+1),font=f1,fill=WH)
    d.text((255,yy+30),a,font=F(46),fill=(60,20,80));d.text((255,yy+102),b_,font=F(30,'SemiBold'),fill=(120,80,130));yy+=200
sticker_slot(im,yy+90)
for i,k in enumerate(['natural-300','maracuja-300','oreo-300']):tall(im,PH(k),60+i*335,yy+190,300,520,32)
foot(im);save(im,'story-10-como-pedir.jpg')
