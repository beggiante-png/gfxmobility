# Stories 1080x1920 do Jujuka Doces e Refrescos (Itaquaquecetuba-SP). Rodar: python3 gerar.py
# Fotos: fotos/p_<sabor>-<tamanho>-3.jpg = fotos quadradas do cardápio, topo.jpg = banner, logo.png
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os,math,random,json
H=os.path.dirname(os.path.abspath(__file__));FO=H+'/fotos/'
W,HH=1080,1920
INTER='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def F(s,w='ExtraBold'):return ImageFont.truetype(INTER%w,s)
YEL=(255,214,0);WH=(255,255,255);RED=(225,50,140);GRN=(125,45,190);GOLD=(255,200,60);PINK=(255,120,190)

def bg(seed=0):
    im=Image.new('RGB',(W,HH));d=ImageDraw.Draw(im)
    for y in range(HH):
        k=y/HH;d.line((0,y,W,y),fill=(int(120-56*k),int(20+0*k),int(150-70*k)))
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
    f=F(46);bb=d.textbbox((0,0),label,font=f);d.text((W/2-(bb[2]-bb[0])/2-bb[0],cy-(bb[3]-bb[1])/2-bb[1]),label,font=f,fill=(130,20,90))
def arrow(im,cx,y0,y1,c=YEL):
    d=ImageDraw.Draw(im);d.line((cx,y0,cx,y1-10),fill=c,width=14);d.polygon([(cx-34,y1-40),(cx+34,y1-40),(cx,y1+10)],fill=c)
def save(im,n):im.convert('RGB').save(H+'/'+n,quality=92,optimize=True);print(n)
def foot(im,y=1850):txt(im,'@jujuka_doceserefrescos  ·  WhatsApp (11) 92730-9864',W/2,y,32,WH,'SemiBold',False)
LINK='COLE O LINK AQUI'
def sq(im,name,x,y,w,r=44,border=GOLD,bw=8):card(im,x,y,w,w,name,None,r,border,bw)
P=lambda k:'p_%s-2.jpg'%k
GAR=[('tradicional500','Tradicional','500 ml',20),('ninho-nutella500','Ninho com Nutella','500 ml',26),('nutella500','Nutella','500 ml',26),('mousse-maracuja300','Mousse de maracujá','300 ml',15),('mousse-morango300','Mousse de morango','300 ml',15),('pacoca300','Paçoca','300 ml',15)]
DOC=[('mousse-limao','Mousse de limão',8),('mousse-morango','Mousse de morango',8),('surpresa-morango','Surpresa de morango',20),('bebida-morango-choc','Bebida gourmet de morango com chocolate',18)]
def brl(v):return 'R$ %d,00'%v

# 1 — agora temos cardápio digital
im=bg(1);corner(im);lights(im,0,30)
logo(im,W/2,240,170)
y=txt(im,'AGORA TEMOS',W/2,430,84,YEL)+8
y=txt(im,'CARDÁPIO',W/2,y,150,WH)-10
y=txt(im,'DIGITAL!',W/2,y,150,YEL)
card(im,90,y+40,900,428,'topo.jpg',None,48,GOLD)
y=y+40+428+50
y=pill(im,W/2,y,'Acesse pelo link da bio',54,RED)
arrow(im,W/2,y+14,y+90)
sticker_slot(im,y+185,LINK)
foot(im);save(im,'story-1-cardapio-digital.jpg')

# 2 — acesse pelo link
im=bg(2);corner(im);lights(im,0,30)
y=txt(im,'PEÇA PELO',W/2,300,100,WH)+0
y=txt(im,'CARDÁPIO DIGITAL',W/2,y+0,92,YEL)
y=txt(im,'rápido, fácil e direto no WhatsApp',W/2,y+14,44,WH,'SemiBold')
for k,sab in enumerate(['tradicional500','ninho-nutella500','mousse-maracuja300']):sq(im,P(sab),50+k*340,y+60,320,36,WH,7)
y=y+60+320+50
y=pill(im,W/2,y,'Acesse pelo link',58,RED)
arrow(im,W/2,y+12,y+85)
sticker_slot(im,y+180,LINK,140,740)
foot(im);save(im,'story-2-acesse-pelo-link.jpg')

# 3 — estamos abertos (logo da loja)
im=bg(3);corner(im);lights(im,0,30)
star(im,W/2,300,52)
y=txt(im,'ESTAMOS',W/2,360,120,WH)
y=txt(im,'ABERTOS!',W/2,y+0,170,YEL)
logo(im,W/2,y+30,620)
y=y+30+620+50
y=pill(im,W/2,y,'Peça agora pelo link da bio',50,RED)
sticker_slot(im,y+130,LINK,120,700)
foot(im);save(im,'story-3-estamos-abertos.jpg')

# 4 — estamos encerrando (logo da loja, sem convite para pedir)
im=bg(4);corner(im);lights(im,0,30)
y=txt(im,'ESTAMOS',W/2,300,110,WH)
y=txt(im,'ENCERRANDO',W/2,y+0,140,YEL)
y=txt(im,'por hoje!',W/2,y+0,100,WH)
y=pill(im,W/2,y+30,'Obrigado pela preferência!',50,GRN)
logo(im,W/2,y+40,520)
yy=y+40+520+50
card_h=200
shadow(im,(110,yy,970,yy+card_h),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((110,yy,970,yy+card_h),50,fill=(255,255,255,240))
for t_,sz,fw,dy,col in (('Amanhã voltamos!',64,'ExtraBold',32,(100,20,110)),('Até lá, doces e refrescos esperando por você',32,'SemiBold',125,(120,70,130))):
    f_=F(sz,fw);d.text((W/2-d.textlength(t_,font=f_)/2,yy+dy),t_,font=f_,fill=col)
foot(im);save(im,'story-4-encerrando.jpg')

# 5 — açaí de garrafa
im=bg(5);corner(im);lights(im,0,30)
y=txt(im,'AÇAÍ DE GARRAFA',W/2,290,98,YEL)
y=txt(im,'geladinho e cremoso',W/2,y+8,46,WH,'SemiBold')
yy=y+50
for i,(k,nome,tam,pr) in enumerate(GAR):
    r_,c_=divmod(i,3);x=60+c_*330;y_=yy+r_*520
    sq(im,P(k),x,y_,300,34,WH,7)
    txt(im,nome,x+150,y_+315,28,WH,'ExtraBold');txt(im,tam,x+150,y_+352,26,YEL,'SemiBold',False)
    pill(im,x+150,y_+395,brl(pr),36,RED if pr>=20 else GRN,px=26,py=12)
y=pill(im,W/2,yy+2*520+10,'Peça pelo link da bio',48,RED)
foot(im);save(im,'story-5-acai-garrafa.jpg')

# 6 — doces e bebida gourmet
im=bg(6);corner(im);lights(im,0,30)
y=txt(im,'DOCES E',W/2,290,100,WH)
y=txt(im,'BEBIDA GOURMET',W/2,y+0,96,YEL)
y=txt(im,'sobremesas geladinhas para adoçar o seu dia',W/2,y+10,38,WH,'SemiBold')
yy=y+60
for i,(k,nome,pr) in enumerate(DOC):
    r_,c_=divmod(i,2);x=70+c_*480;y_=yy+r_*560
    sq(im,P(k),x,y_,440,40,WH,8)
    nm=nome if len(nome)<24 else 'Bebida gourmet de morango'
    txt(im,nm,x+220,y_+458,32,WH,'ExtraBold');pill(im,x+220,y_+500,brl(pr),34,RED if pr>=18 else GRN,px=26,py=10)
foot(im);save(im,'story-6-doces.jpg')

# 7 — programa de fidelidade
im=bg(7);corner(im);lights(im,0,30)
y=txt(im,'PROGRAMA',W/2,290,100,WH)
y=txt(im,'FIDELIDADE',W/2,y+0,140,YEL)
y=txt(im,'a cada 10 pedidos você ganha',W/2,y+14,50,WH,'SemiBold')
y=txt(im,'1 GARRAFA',W/2,y+6,100,YEL)
y=txt(im,'GRÁTIS!',W/2,y+0,110,WH)
cx0,cy0,cw,ch=80,y+50,920,500
shadow(im,(cx0,cy0,cx0+cw,cy0+ch),60,12,16,120);d=ImageDraw.Draw(im);d.rounded_rectangle((cx0,cy0,cx0+cw,cy0+ch),60,fill=(255,255,255,245))
d.text((W/2-d.textlength('MEU CARTÃO FIDELIDADE',font=F(44))/2,cy0+34),'MEU CARTÃO FIDELIDADE',font=F(44),fill=(150,30,120))
R=62
for i in range(10):
    r_,c_=divmod(i,5);x=cx0+110+c_*175;yy=cy0+150+r_*170
    if i<9:
        d.ellipse((x-R,yy-R,x+R,yy+R),fill=(255,238,248),outline=(200,70,150),width=5)
        f=F(52);t=str(i+1);bb=d.textbbox((0,0),t,font=f);d.text((x-(bb[2]-bb[0])/2-bb[0],yy-(bb[3]-bb[1])/2-bb[1]),t,font=f,fill=(200,70,150))
    else:
        d.ellipse((x-R-8,yy-R-8,x+R+8,yy+R+8),fill=GRN,outline=GOLD,width=8)
        f=F(34);t='GRÁTIS';bb=d.textbbox((0,0),t,font=f);d.text((x-(bb[2]-bb[0])/2-bb[0],yy-(bb[3]-bb[1])/2-bb[1]),t,font=f,fill=WH)
ball(im,90,cy0+ch+40,30,GOLD);ball(im,990,cy0+ch+50,30,RED)
y=cy0+ch+90
y=pill(im,W/2,y,'Peça pelo link da bio e junte seus pedidos',44,RED)
sticker_slot(im,y+120,LINK,120,700)
foot(im);save(im,'story-7-fidelidade.jpg')

# 8 — como pedir
im=bg(8);corner(im);lights(im,0,30)
y=txt(im,'COMO PEDIR',W/2,300,120,YEL)
y=txt(im,'é fácil e rapidinho',W/2,y+8,54,WH,'SemiBold')
passos=[('1','Acesse o link da bio','Cardápio digital sempre atualizado'),('2','Escolha o que você quer','Garrafas, doces e bebida gourmet'),('3','Envie pelo WhatsApp','Seu pedido chega prontinho pra gente')]
yy=y+60
for n,t,s_ in passos:
    shadow(im,(80,yy,1000,yy+190),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((80,yy,1000,yy+190),50,fill=(255,255,255,240))
    d.ellipse((110,yy+35,230,yy+155),fill=RED);f=F(84);bb=d.textbbox((0,0),n,font=f);d.text((170-(bb[2]-bb[0])/2-bb[0],yy+95-(bb[3]-bb[1])/2-bb[1]),n,font=f,fill=WH)
    d.text((260,yy+36),t,font=F(46),fill=(100,20,110));d.text((260,yy+110),s_,font=F(33,'Medium'),fill=(120,70,130));yy+=225
sticker_slot(im,yy+110,LINK,140,720)
for k,x in zip(['tradicional500','surpresa-morango','mousse-limao'],[90,400,710]):sq(im,P(k),x,yy+235,280,34,GOLD,7)
foot(im);save(im,'story-8-como-pedir.jpg')
