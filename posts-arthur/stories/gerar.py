# Stories 1080x1920 do Brownie do Arthur. Rodar: python3 gerar.py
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

TEAL=(31,143,147);TEAL2=(111,211,214);OR=(241,154,74);CH=(26,15,11);CRE=(251,239,227)
def bg3(seed=0):
    im=Image.new('RGB',(W,HH));d=ImageDraw.Draw(im)
    for y in range(HH):
        k=y/HH;d.line((0,y,W,y),fill=(int(58-30*k),int(34-18*k),int(24-12*k)))
    im=im.convert('RGBA');ov=Image.new('RGBA',(W,HH),(0,0,0,0));o=ImageDraw.Draw(ov);r=random.Random(seed)
    for _ in range(16):
        x,y,s_=r.randint(0,W),r.randint(0,HH),r.randint(40,120);c=r.choice([TEAL2,OR,(255,255,255)]);o.ellipse((x-s_,y-s_,x+s_,y+s_),fill=c+(r.randint(10,26),))
    ov=ov.filter(ImageFilter.GaussianBlur(12));im=Image.alpha_composite(im,ov)
    d=ImageDraw.Draw(im);d.rounded_rectangle((26,26,W-26,HH-26),46,outline=TEAL2+(170,),width=4);d.rounded_rectangle((40,40,W-40,HH-40),38,outline=OR+(80,),width=2)
    for x in range(110,W-100,52):d.ellipse((x,86,x+16,102),fill=OR+(255,));d.ellipse((x,HH-102,x+16,HH-86),fill=OR+(255,))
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
    f=F(46);bb=d.textbbox((0,0),label,font=f);d.text((W/2-(bb[2]-bb[0])/2-bb[0],cy-(bb[3]-bb[1])/2-bb[1]),label,font=f,fill=(20,100,105))
def foot(im,y=1850):txt(im,'@browniedoarthurr  ·  WhatsApp (21) 97986-9474',W/2,y,32,WH,'SemiBold',False)
def sq(im,name,x,y,w,r=44,border=WH,bw=8):card(im,x,y,w,w,name,None,r,border,bw)
def banner(im,y):
    b=Image.open(FO+'topo-v1.jpg').convert('RGB');w=940;h=int(b.height*w/b.width);b=b.resize((w,h),Image.LANCZOS)
    shadow(im,(70,y,70+w,y+h),40,12,16,110);m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),40,fill=255)
    d=ImageDraw.Draw(im);d.rounded_rectangle((60,y-10,70+w+10,y+h+10),48,fill=TEAL2);im.paste(b,(70,y),m);return y+h
def lg(im,cx,y,s):
    L=Image.open(FO+'logo.png').convert('RGBA').resize((s,s),Image.LANCZOS);im.alpha_composite(L,(int(cx-s/2),int(y)))
PH=lambda k:'p_%s-v1.jpg'%k

# 1 — agora temos cardápio digital
im=bg3(1);y=txt(im,'AGORA TEMOS',W/2,230,84,TEAL2);y=txt(im,'CARDÁPIO',W/2,y+4,140,WH);y=txt(im,'DIGITAL!',W/2,y,160,OR)
y=banner(im,y+60);y=pill(im,W/2,y+70,'Acesse pelo link da bio',50,TEAL);arrow(im,W/2,y+12,y+90);sticker_slot(im,y+190)
foot(im);save(im,'story-1-cardapio-digital.jpg')
# 2 — peça pelo cardápio
im=bg3(2);lg(im,W/2,170,330);y=txt(im,'PEÇA PELO',W/2,520,100,WH);y=txt(im,'CARDÁPIO DIGITAL',W/2,y,100,OR);y=txt(im,'rápido e direto no WhatsApp',W/2,y+10,40,WH,'SemiBold')
for i,k in enumerate(['recheado','palito','cookie']):sq(im,PH(k),50+i*340,y+60,310,36,TEAL2,7)
y=y+60+310+60;y=pill(im,W/2,y,'Acesse pelo link da bio',50,TEAL);arrow(im,W/2,y+12,y+90);sticker_slot(im,y+190)
foot(im);save(im,'story-2-peca-pelo-cardapio.jpg')
# 3 — brownie recheado
im=bg3(3);y=txt(im,'BROWNIE',W/2,230,130,TEAL2);y=txt(im,'RECHEADO',W/2,y-10,150,WH)
sq(im,PH('recheado'),130,y+30,820,60,OR,10);y=y+30+820+50
y=pill(im,W/2,y,'por apenas R$ 9,00',70,OR,CH)
for i,r_ in enumerate(['Beijinho','Brigadeiro','Doce de leite','Ninho','Nutella','Oreo']):
    cx=70+150+(i%3)*330;yy=y+50+(i//3)*92;d=ImageDraw.Draw(im);d.rounded_rectangle((cx-145,yy,cx+145,yy+68),34,fill=TEAL)
    f_=F(33);d.text((cx-d.textlength(r_,font=f_)/2,yy+14),r_,font=f_,fill=WH)
foot(im);save(im,'story-3-brownie-recheado.jpg')
# 4 — cookie
im=bg3(4);y=txt(im,'COOKIE',W/2,230,170,OR);y=txt(im,'crocante por fora,',W/2,y,52,WH,'SemiBold');y=txt(im,'apaixonante por dentro',W/2,y,52,TEAL2,'ExtraBold')
sq(im,PH('cookie'),130,y+40,820,60,TEAL2,10);y=y+40+820+50
y=pill(im,W/2,y,'R$ 11,00',80,OR,CH);y=txt(im,'recheio de Nutella e Kinder',W/2,y+30,48,WH,'SemiBold')
foot(im);save(im,'story-4-cookie.jpg')
# 5 — linha de brownies
im=bg3(5);y=txt(im,'ESCOLHA O SEU',W/2,230,100,WH);y=txt(im,'FAVORITO',W/2,y,160,OR)
items=[('tradicional','Tradicional'),('palito','No palito'),('bombom','Bombom'),('mini-tradicional','Mini tradicional'),('mini-recheado','Mini recheado'),('recheado','Recheado')]
for i,(k,n) in enumerate(items):
    x=50+(i%3)*340;yy=y+50+(i//3)*400;sq(im,PH(k),x,yy,310,36,TEAL2,7);txt(im,n,x+155,yy+326,30,WH,'ExtraBold')
yy=y+50+2*400+20;yy=pill(im,W/2,yy,'Peça pelo link da bio',50,TEAL);sticker_slot(im,yy+130,LINK,130,720)
foot(im);save(im,'story-5-escolha-o-seu.jpg')
# 6 — festas e eventos
im=bg3(6);lg(im,W/2,160,300);y=txt(im,'FESTAS · EVENTOS',W/2,500,84,TEAL2);y=txt(im,'CORPORATIVO',W/2,y,100,WH);y=txt(im,'& REVENDA',W/2,y,120,OR)
sq(im,PH('bombom'),60,y+50,460,44,OR,7);sq(im,PH('mini-tradicional'),560,y+50,460,44,TEAL2,7)
y=y+50+460+60;y=txt(im,'Brownies artesanais com sabor e propósito',W/2,y,44,WH,'SemiBold')
y=pill(im,W/2,y+40,'Peça seu orçamento pelo WhatsApp',46,TEAL);sticker_slot(im,y+170)
foot(im);save(im,'story-6-festas-eventos.jpg')
# 7 — estamos abertos
im=bg3(7);y=txt(im,'ESTAMOS',W/2,280,120,WH);y=txt(im,'ABERTOS!',W/2,y,190,OR)
lg(im,W/2,y+30,500);y=y+30+500+40;y=txt(im,'24 horas, todo dia',W/2,y,56,TEAL2)
y=pill(im,W/2,y+40,'Peça pelo link da bio',48,TEAL);sticker_slot(im,y+130,LINK,120,700)
foot(im);save(im,'story-7-estamos-abertos.jpg')
# 8 — já fez seu pedido
im=bg3(8);y=txt(im,'JÁ FEZ O SEU',W/2,260,100,WH);y=txt(im,'PEDIDO HOJE?',W/2,y,120,OR);y=txt(im,'brownie, cookie ou bombom',W/2,y+10,44,TEAL2,'SemiBold')
for i,k in enumerate(['tradicional','recheado','cookie']):sq(im,PH(k),50+i*340,y+60,310,36,TEAL2,7)
y=y+60+310+60;y=pill(im,W/2,y,'Peça pelo link da bio',54,TEAL);arrow(im,W/2,y+12,y+85);sticker_slot(im,y+185)
foot(im);save(im,'story-8-ja-fez-seu-pedido.jpg')
# 9 — como pedir
im=bg3(9);y=txt(im,'COMO PEDIR',W/2,260,130,OR);y=txt(im,'é fácil e rapidinho',W/2,y,48,WH,'SemiBold');yy=y+60
def caixa(im,y,h,x0=70,x1=1010):
    shadow(im,(x0,y,x1,y+h),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((x0,y,x1,y+h),50,fill=(255,255,255,240));return d
for n_,(a,b_) in enumerate([('Acesse o link da bio','Cardápio digital sempre atualizado'),('Escolha o seu brownie','Tradicional, recheado, palito, cookie…'),('Envie pelo WhatsApp','Seu pedido chega prontinho pra gente')]):
    d=caixa(im,yy,170);d.ellipse((100,yy+25,220,yy+145),fill=TEAL);f1=F(70);d.text((160-d.textlength(str(n_+1),font=f1)/2,yy+38),str(n_+1),font=f1,fill=WH)
    d.text((255,yy+30),a,font=F(46),fill=(40,22,16));d.text((255,yy+102),b_,font=F(29,'SemiBold'),fill=(110,80,70));yy+=200
sticker_slot(im,yy+90)
for i,k in enumerate(['mini-recheado','palito','recheado']):sq(im,PH(k),60+i*335,yy+210,300,34,TEAL2,7)
foot(im);save(im,'story-9-como-pedir.jpg')
