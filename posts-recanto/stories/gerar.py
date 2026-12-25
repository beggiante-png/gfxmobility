# Stories 1080x1920 do Recanto do Lanche (Natal). Rodar: python3 gerar.py
# Fotos: fotos/ = fotos quadradas do cardápio do site, topo.jpg = banner, logo.png
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os,math,random,json
H=os.path.dirname(os.path.abspath(__file__));FO=H+'/fotos/'
W,HH=1080,1920
INTER='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def F(s,w='ExtraBold'):return ImageFont.truetype(INTER%w,s)
YEL=(255,214,0);WH=(255,255,255);RED=(214,44,36);GRN=(18,96,58);GOLD=(255,200,60);PINK=(255,120,190)

def bg(seed=0):
    im=Image.new('RGB',(W,HH));d=ImageDraw.Draw(im)
    for y in range(HH):
        k=y/HH;d.line((0,y,W,y),fill=(int(120-48*k),int(14-4*k),int(20-6*k)))
    im=im.convert('RGBA');ov=Image.new('RGBA',(W,HH),(0,0,0,0));o=ImageDraw.Draw(ov)
    for i in range(-3,8):o.polygon([(i*260,0),(i*260+90,0),(i*260+990,HH),(i*260+900,HH)],fill=(255,255,255,9))
    r=random.Random(seed)
    for _ in range(70):  # neve
        x,y,s=r.randint(0,W),r.randint(0,HH),r.choice([3,4,5,7,9]);o.ellipse((x-s,y-s,x+s,y+s),fill=(255,255,255,r.randint(70,170)))
    for _ in range(9):   # flocos grandes
        x,y=r.randint(30,W-30),r.randint(30,HH-30);flake(o,x,y,r.randint(18,32),(255,255,255,120))
    return Image.alpha_composite(im,ov)
def flake(o,x,y,s,c):
    for a in range(0,180,60):
        dx,dy=math.cos(math.radians(a))*s,math.sin(math.radians(a))*s;o.line((x-dx,y-dy,x+dx,y+dy),fill=c,width=3)
def lights(im,y0=0,amp=34,n=9):
    d=ImageDraw.Draw(im);pts=[(x,y0+amp*math.sin(x/W*math.pi*n/1.5)*0.5+amp*0.5) for x in range(-10,W+20,6)]
    d.line(pts,fill=(20,60,30),width=6)
    cols=[RED,GOLD,(80,200,120),(120,170,255),PINK]
    g=Image.new('RGBA',(W,HH),(0,0,0,0));gd=ImageDraw.Draw(g)
    for i in range(n+1):
        x=int(i*W/n)+10;y=int(y0+amp*math.sin(x/W*math.pi*n/1.5)*0.5+amp*0.5)+8;c=cols[i%5]
        gd.ellipse((x-34,y-8,x+34,y+70),fill=c+(110,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    d=ImageDraw.Draw(im)
    for i in range(n+1):
        x=int(i*W/n)+10;y=int(y0+amp*math.sin(x/W*math.pi*n/1.5)*0.5+amp*0.5)+8;c=cols[i%5]
        d.rectangle((x-6,y-4,x+6,y+8),fill=(60,60,60));d.ellipse((x-15,y+4,x+15,y+44),fill=c);d.ellipse((x-8,y+10,x-1,y+20),fill=(255,255,255,200))
def pine(im,x,y,L,ang,flip=1):
    d=ImageDraw.Draw(im);a=math.radians(ang)
    for i in range(0,L,11):
        px,py=x+math.cos(a)*i*flip,y+math.sin(a)*i;ln=34*(1-i/(L*1.15))+10
        for s in (-1,1):
            qa=a+s*math.radians(52)*flip if flip==1 else a+s*math.radians(52)
            d.line((px,py,px+math.cos(qa)*ln*flip,py+math.sin(qa)*ln),fill=GRN if (i//11)%2 else (14,90,48),width=6)
    d.line((x,y,x+math.cos(a)*L*flip,y+math.sin(a)*L),fill=(70,40,20),width=5)
def ball(im,x,y,r,c):
    d=ImageDraw.Draw(im);d.rectangle((x-6,y-r-12,x+6,y-r+2),fill=GOLD);d.ellipse((x-r,y-r,x+r,y+r),fill=c);d.ellipse((x-r*.55,y-r*.65,x-r*.15,y-r*.3),fill=(255,255,255,170))
def berries(im,x,y):
    d=ImageDraw.Draw(im)
    for dx,dy in [(0,0),(16,8),(-14,10)]:d.ellipse((x+dx-9,y+dy-9,x+dx+9,y+dy+9),fill=RED)
def corner(im,top=True):
    pine(im,-10,40,330,18);pine(im,W+10,40,330,162,flip=-1) if False else None
    pine(im,-10,60,360,20);ball(im,150,180,26,RED);ball(im,260,230,20,GOLD);berries(im,60,170)
    pine(im,W+10,60,360,160);ball(im,W-150,180,26,GOLD);ball(im,W-250,235,20,RED);berries(im,W-70,175)
def star(im,x,y,r,c=GOLD):
    d=ImageDraw.Draw(im);p=[]
    for i in range(10):
        rr=r if i%2==0 else r*.45;a=math.radians(-90+i*36);p.append((x+rr*math.cos(a),y+rr*math.sin(a)))
    d.polygon(p,fill=c)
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
def bottle(i):  # recorte vertical centrado na garrafa (fotos 16:9)
    n='p%02d.jpg'%i;I=Image.open(FO+n);w,h=I.size
    if w>h:cw=int(h*0.62);return n,((w-cw)//2,0,(w+cw)//2,h)
    return n,None
def logo(im,cx,y,s=170):
    L=Image.open(FO+'logo.png').convert('RGBA').resize((s,s),Image.LANCZOS);im.alpha_composite(L,(int(cx-s/2),int(y)))
def sticker_slot(im,cy,label='COLE O LINK AQUI',h=150,w=760):
    # espaço onde a pessoa coloca o adesivo "Link" do Instagram
    d=ImageDraw.Draw(im);x0,x1=(W-w)//2,(W+w)//2
    shadow(im,(x0,cy-h//2,x1,cy+h//2),h//2,8,12,90);d=ImageDraw.Draw(im)
    d.rounded_rectangle((x0,cy-h//2,x1,cy+h//2),h//2,fill=(255,255,255,235))
    # tracejado
    pr=h//2-14;box=(x0+14,cy-h//2+14,x1-14,cy+h//2-14)
    seg=22
    for x in range(box[0]+pr,box[2]-pr,seg*2):
        d.line((x,box[1],min(x+seg,box[2]-pr),box[1]),fill=RED,width=5);d.line((x,box[3],min(x+seg,box[2]-pr),box[3]),fill=RED,width=5)
    d.arc((box[0],box[1],box[0]+2*pr,box[3]),90,270,fill=RED,width=5);d.arc((box[2]-2*pr,box[1],box[2],box[3]),270,90,fill=RED,width=5)
    f=F(46);bb=d.textbbox((0,0),label,font=f);d.text((W/2-(bb[2]-bb[0])/2-bb[0],cy-(bb[3]-bb[1])/2-bb[1]),label,font=f,fill=(150,24,24))
def arrow(im,cx,y0,y1,c=YEL):
    d=ImageDraw.Draw(im);d.line((cx,y0,cx,y1-10),fill=c,width=14);d.polygon([(cx-34,y1-40),(cx+34,y1-40),(cx,y1+10)],fill=c)
def save(im,n):im.convert('RGB').save(H+'/'+n,quality=92,optimize=True);print(n)
def foot(im,y=1850):txt(im,'Recanto do Lanche  ·  WhatsApp (33) 99872-7334',W/2,y,32,WH,'SemiBold',False)
LINK='COLE O LINK AQUI'
def sq(im,name,x,y,w,r=44,border=GOLD,bw=8):card(im,x,y,w,w,name,None,r,border,bw)
def placa(im,cx,y,w=640):
    P=Image.open(FO+'placa.png').convert('RGBA');h=int(P.height*w/P.width);P=P.resize((w,h),Image.LANCZOS)
    m=Image.new('L',P.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,P.width-1,P.height-1),36,fill=255);im.paste(P,(int(cx-w/2),int(y)),m);return y+h
def caixa(im,y,h,x0=90,x1=990):
    shadow(im,(x0,y,x1,y+h),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((x0,y,x1,y+h),50,fill=(255,255,255,240));return d
def preco(d,cx,y,txt_,size=84,col=(190,30,30)):
    f=F(size);d.text((cx-d.textlength(txt_,font=f)/2,y),txt_,font=f,fill=col)

# 1 — peça já o seu frango assado
im=bg(1);corner(im);lights(im,0,30)
y=placa(im,W/2,235,600)+30
y=txt(im,'PEÇA JÁ O SEU',W/2,y,80,WH)
y=txt(im,'FRANGO ASSADO',W/2,y,118,YEL)
y=txt(im,'especial de Natal',W/2,y+6,52,WH,'SemiBold')
card(im,120,y+40,840,700,'frango-assado.jpg',None,56,GOLD)
y=y+40+700+40
y=pill(im,W/2,y,'Peça pelo cardápio digital',52,RED)
arrow(im,W/2,y+10,y+78)
sticker_slot(im,y+170,LINK,130,740)
foot(im);save(im,'story-1-peca-ja-frango-assado.jpg')

# 2 — frango assado e preços
im=bg(2);corner(im);lights(im,0,30)
y=txt(im,'FRANGO',W/2,290,130,WH)
y=txt(im,'ASSADO',W/2,y,160,YEL)
y=txt(im,'o sabor da sua ceia',W/2,y+6,54,WH,'SemiBold')
card(im,150,y+40,780,620,'frango-assado.jpg',None,56,GOLD)
y=y+40+620+50
d=caixa(im,y,260);d.text((W/2-d.textlength('A PARTIR DE',font=F(38))/2,y+20),'A PARTIR DE',font=F(38),fill=(120,60,40))
preco(d,W/2,y+60,'R$ 55,00',112)
d.text((W/2-d.textlength('ou R$ 65,00',font=F(40,'SemiBold'))/2,y+195),'ou R$ 65,00',font=F(40,'SemiBold'),fill=(120,60,40))
y=pill(im,W/2,y+300,'Garanta o seu pelo link da bio',48,RED)
foot(im);save(im,'story-2-frango-assado-precos.jpg')

# 3 — ceia completa
im=bg(3);corner(im);lights(im,0,30)
y=txt(im,'ASSADOS DO RECANTO',W/2,290,84,YEL)
y=txt(im,'especial de Natal',W/2,y+6,52,WH,'SemiBold')
yy=y+50
itens=[('frango-assado.jpg','Frango assado','R$ 55 · R$ 65'),('feijao-tropeiro.jpg','Feijão tropeiro','R$ 25 · R$ 30'),('salpicao.jpg','Salpicão','R$ 25 · R$ 30'),('coxa-sobrecoxa-com-batata.jpg','Coxa e sobrecoxa com batata','R$ 10 un. · R$ 45 kg')]
for i,(f,n,p_) in enumerate(itens):
    r_,c_=divmod(i,2);x=70+c_*480;y_=yy+r_*560
    sq(im,f,x,y_,440,40,WH,8)
    nm=n if len(n)<20 else 'Coxa e sobrecoxa'
    txt(im,nm,x+220,y_+456,34,WH,'ExtraBold');pill(im,x+220,y_+500,p_,30,RED,px=24,py=9)
foot(im);save(im,'story-3-assados-do-recanto.jpg')

# 4 — acompanhamentos
im=bg(4);corner(im);lights(im,0,30)
y=txt(im,'COMPLETE A SUA CEIA',W/2,290,80,YEL)
y=txt(im,'com os acompanhamentos do Recanto',W/2,y+8,40,WH,'SemiBold')
yy=y+50
for f,n,p1,p2 in (('feijao-tropeiro.jpg','Feijão tropeiro','R$ 25,00','R$ 30,00'),('salpicao.jpg','Salpicão','R$ 25,00','R$ 30,00')):
    d=caixa(im,yy,420,60,1020);card(im,90,yy+30,360,360,f,None,36,GOLD,6)
    d=ImageDraw.Draw(im);d.text((480,yy+50),n,font=F(56),fill=(150,24,24))
    d.text((480,yy+160),p1,font=F(70),fill=(190,30,30));d.text((480,yy+250),'ou '+p2,font=F(54),fill=(190,30,30))
    yy+=455
y=pill(im,W/2,yy+4,'Peça pelo link da bio',48,RED)
foot(im);save(im,'story-4-acompanhamentos.jpg')

# 5 — coxa e sobrecoxa com batata
im=bg(5);corner(im);lights(im,0,30)
y=txt(im,'COXA E SOBRECOXA',W/2,290,86,WH)
y=txt(im,'ASSADA COM BATATA',W/2,y,76,YEL)
card(im,130,y+40,820,660,'coxa-sobrecoxa-com-batata.jpg',None,56,GOLD)
y=y+40+660+50
d=caixa(im,y,200,110,970)
d.text((300-d.textlength('UNIDADE',font=F(34))/2,y+22),'UNIDADE',font=F(34),fill=(120,60,40));preco(d,300,y+70,'R$ 10',96)
d.text((780-d.textlength('QUILO',font=F(34))/2,y+22),'QUILO',font=F(34),fill=(120,60,40));preco(d,780,y+70,'R$ 45',96)
d.line((540,y+28,540,y+172),fill=(210,170,100),width=4)
y=pill(im,W/2,y+240,'Peça pelo cardápio digital',48,RED)
foot(im);save(im,'story-5-coxa-e-sobrecoxa.jpg')

# 6 — faça já o seu pedido (cardápio digital)
im=bg(6);corner(im);lights(im,0,30)
star(im,W/2,290,50)
y=txt(im,'FAÇA JÁ',W/2,340,120,WH)
y=txt(im,'O SEU PEDIDO!',W/2,y,110,YEL)
y=txt(im,'estamos organizando as entregas',W/2,y+12,44,WH,'SemiBold')
y=txt(im,'para atender você mais cedo',W/2,y+4,44,WH,'SemiBold')
y=placa(im,W/2,y+50,620)+40
for k,x in zip(['frango-assado.jpg','feijao-tropeiro.jpg','salpicao.jpg'],[50,380,710]):sq(im,k,x,y,320,36,WH,7)
y=y+320+50
y=pill(im,W/2,y,'Peça pelo link da bio',54,RED)
arrow(im,W/2,y+10,y+78)
sticker_slot(im,y+170,LINK,130,740)
foot(im);save(im,'story-6-faca-ja-o-seu-pedido.jpg')
