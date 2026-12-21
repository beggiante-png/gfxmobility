# Stories 1080x1920 de Natal - Meu Açaí na Garrafa. Rodar: python3 gerar.py
# Fotos: fotos/pNN.jpg = produtos do cardápio (mesma ordem do site), topo.jpg = foto das garrafas, logo.png
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os,math,random,json
H=os.path.dirname(os.path.abspath(__file__));FO=H+'/fotos/'
W,HH=1080,1920
INTER='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def F(s,w='ExtraBold'):return ImageFont.truetype(INTER%w,s)
YEL=(255,214,0);WH=(255,255,255);RED=(214,40,57);GRN=(24,120,64);GOLD=(255,200,60);PINK=(255,120,190)
PRODS=json.load(open(FO+'prods.json'))
def bg(seed=0):
    im=Image.new('RGB',(W,HH));d=ImageDraw.Draw(im)
    for y in range(HH):
        k=y/HH;d.line((0,y,W,y),fill=(int(88-44*k),int(14+0*k),int(160-78*k)))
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
    f=F(46);bb=d.textbbox((0,0),label,font=f);d.text((W/2-(bb[2]-bb[0])/2-bb[0],cy-(bb[3]-bb[1])/2-bb[1]),label,font=f,fill=(120,20,60))
def arrow(im,cx,y0,y1,c=YEL):
    d=ImageDraw.Draw(im);d.line((cx,y0,cx,y1-10),fill=c,width=14);d.polygon([(cx-34,y1-40),(cx+34,y1-40),(cx,y1+10)],fill=c)
def foot(im,y=1790):
    txt(im,'@meuacai10  ·  WhatsApp (69) 98106-8893',W/2,y,34,WH,'SemiBold',False)
def save(im,n):im.convert('RGB').save(H+'/'+n,quality=92,optimize=True);print(n)

# 1 — Agora temos cardápio digital (link da bio)
im=bg(1);corner(im);lights(im,0,30)
logo(im,W/2,240,170)
y=txt(im,'AGORA TEMOS',W/2,430,84,YEL)+8
y=txt(im,'CARDÁPIO',W/2,y,150,WH)-10
y=txt(im,'DIGITAL!',W/2,y,150,YEL)
card(im,90,y+40,900,506,'topo.jpg',(0,0,1344,756),48,GOLD)
y=y+40+506+50
y=pill(im,W/2,y,'Peça pelo link da bio',54,RED)
arrow(im,W/2,y+18,y+100)
sticker_slot(im,y+175,'COLE O LINK AQUI')
foot(im,1810);save(im,'story-1-cardapio-digital.jpg')

# 2 — Link na bio (versão com instagram)
im=bg(2);corner(im);lights(im,0,30)
y=txt(im,'O MELHOR AÇAÍ',W/2,300,96,WH)+4
y=txt(im,'NA GARRAFA',W/2,y,130,YEL)
y=txt(im,'agora com cardápio digital',W/2,y+14,50,WH,'SemiBold')
b=[bottle(i) for i in (9,13,2)]
xs=[70,380,690];ys=[690,650,690]
for (n,c),x,yy in zip(b,xs,ys):card(im,x,yy,320,640,n,c,36,WH,8)
txt(im,'Tentação',xs[0]+160,ys[0]+668,42,WH);txt(im,'Três leite',xs[1]+160,ys[1]+668,42,WH);txt(im,'Nutella',xs[2]+160,ys[2]+668,42,WH)
y=pill(im,W/2,1440,'Acesse pelo link da bio',58,RED)
arrow(im,W/2,y+10,y+70)
sticker_slot(im,y+165,'COLE O LINK AQUI',130,740)
foot(im,1850)
save(im,'story-2-acesse-pelo-link.jpg')

# 3 — Natal com sabor (3 especiais)
im=bg(3);corner(im);lights(im,0,30)
star(im,W/2,300,52)
y=txt(im,'Natal com',W/2,350,110,WH)+0
y=txt(im,'MUITO SABOR',W/2,y+4,126,YEL)
y=txt(im,'Garrafinhas especiais · R$ 20',W/2,y+16,52,WH,'SemiBold')
b=[bottle(i) for i in (9,13,14)]
xs=[70,380,690];ys=[800,760,800]
for (n,c),x,yy in zip(b,xs,ys):card(im,x,yy,320,640,n,c,40,GOLD,8)
for t,x,yy in zip(['Tentação','Três leite','Nutella + Ovomaltine'],xs,ys):
    pill(im,x+160,yy+668,t if len(t)<12 else 'Nutella + Ovomaltine',28,RED,px=22,py=14)
y=pill(im,W/2,1560,'Peça já pelo cardápio digital',50,GRN)
sticker_slot(im,1750,'COLE O LINK AQUI',120,700)
save(im,'story-3-natal-especiais.jpg')

# 4 — cardápio completo (grade)
im=bg(4);corner(im);lights(im,0,30)
y=txt(im,'NOSSO CARDÁPIO',W/2,300,100,YEL)
y=txt(im,'Garrafinhas de 300 ml',W/2,y+8,52,WH,'SemiBold')
idx=[0,1,2,3,4,5,6,7,8,9,10,11]
cw,chh=230,280;gx=(W-4*cw-3*28)//2
for k,i in enumerate([0,2,5,6,7,8,9,10,11,12,13,14]):
    n,c=bottle(i);r,cc=divmod(k,4);x=gx+cc*(cw+28);yy=y+30+r*(chh+78)
    card(im,x,yy,cw,chh,n,c,26,WH,5)
    price=int(PRODS[i][1]);pill(im,x+cw//2,yy+chh-10,'R$ %d'%price,32,RED if price==20 else (GRN if price==15 else (150,40,170)),px=24,py=10)
txt(im,'R$ 15 clássicas  ·  R$ 18 cremes  ·  R$ 20 especiais',W/2,1600,36,WH,'SemiBold')
pill(im,W/2,1670,'Veja todos no link da bio',48,RED)
foot(im,1830);save(im,'story-4-cardapio.jpg')

# 5 — pote 1 kg
im=bg(5);corner(im);lights(im,0,30)
y=txt(im,'AÇAÍ NO POTE',W/2,300,112,WH)
y=txt(im,'1 KG',W/2,y+0,230,YEL)
card(im,140,y+30,800,640,'p15.jpg',(80,150,1140,1200),60,GOLD,10)
star(im,880,y+40,50)
cy=y+30+640+50
pill(im,W/2,cy,'Apenas R$ 35,00',76,RED,px=60,py=26)
txt(im,'sem xarope de guaraná',W/2,cy+160,48,WH,'SemiBold')
pill(im,W/2,cy+260,'Peça pelo link da bio',46,GRN)
foot(im);save(im,'story-5-pote-1kg.jpg')

# 6 — como pedir
im=bg(6);corner(im);lights(im,0,30)
y=txt(im,'COMO PEDIR',W/2,300,120,YEL)
y=txt(im,'é fácil e rapidinho',W/2,y+8,54,WH,'SemiBold')
passos=[('1','Acesse o link da bio','Cardápio digital sempre atualizado'),('2','Escolha seus sabores','Garrafinhas de 300 ml e pote de 1 kg'),('3','Envie pelo WhatsApp','Seu pedido chega prontinho pra gente')]
yy=y+60
for n,t,s in passos:
    shadow(im,(80,yy,1000,yy+190),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((80,yy,1000,yy+190),50,fill=(255,255,255,240))
    d.ellipse((110,yy+35,230,yy+155),fill=RED);f=F(84);bb=d.textbbox((0,0),n,font=f);d.text((170-(bb[2]-bb[0])/2-bb[0],yy+95-(bb[3]-bb[1])/2-bb[1]),n,font=f,fill=WH)
    d.text((260,yy+36),t,font=F(50),fill=(70,10,110));d.text((260,yy+110),s,font=F(33,'Medium'),fill=(90,60,110));yy+=225
ball(im,120,yy+60,34,GOLD);ball(im,960,yy+70,34,RED)
sticker_slot(im,yy+120,'COLE O LINK AQUI',140,720)
for (n,c),x in zip([bottle(9),bottle(13),bottle(14)],[190,380,570]):card(im,x,yy+250,320,330,n,c,36,GOLD,8) if False else None
xs6=[90,400,710]
for (n,c),x in zip([bottle(9),bottle(13),bottle(14)],xs6):card(im,x,yy+235,280,300,n,((0,0,1,1) if False else c),34,GOLD,7)
foot(im,1840);save(im,'story-6-como-pedir.jpg')
