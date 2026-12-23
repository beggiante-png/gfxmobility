# Stories 1080x1920 do HM Açaí na Garrafa + Batata Gourmet. Rodar: python3 gerar.py
# Fotos: fotos/ = fotos quadradas do cardápio do site, topo.jpg = banner, logo.png
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os,math,random,json
H=os.path.dirname(os.path.abspath(__file__));FO=H+'/fotos/'
W,HH=1080,1920
INTER='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def F(s,w='ExtraBold'):return ImageFont.truetype(INTER%w,s)
YEL=(255,214,0);WH=(255,255,255);RED=(225,50,140);GRN=(70,20,120);GOLD=(255,200,60);PINK=(255,120,190)

def bg(seed=0):
    im=Image.new('RGB',(W,HH));d=ImageDraw.Draw(im)
    for y in range(HH):
        k=y/HH;d.line((0,y,W,y),fill=(int(88-40*k),int(14),int(128-60*k)))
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
def foot(im,y=1850):txt(im,'@hmacai.br  ·  WhatsApp (87) 98179-8710',W/2,y,32,WH,'SemiBold',False)
LINK='COLE O LINK AQUI'
def sq(im,name,x,y,w,r=44,border=GOLD,bw=8):card(im,x,y,w,w,name,None,r,border,bw)
def brl(v):return ('R$ %.2f'%v).replace('.',',')
def grid4(im,y0,items):  # 2x2: foto, nome, preço
    for i,(f,nome,pr) in enumerate(items):
        r_,c_=divmod(i,2);x=70+c_*480;y_=y0+r_*600
        sq(im,f,x,y_,440,40,WH,8);txt(im,nome,x+220,y_+458,38,WH,'ExtraBold');pill(im,x+220,y_+516,pr,38,RED,px=30,py=12)

# 1 — agora temos cardápio digital
im=bg(1);corner(im);lights(im,0,30)
logo(im,W/2,240,170)
y=txt(im,'AGORA TEMOS',W/2,430,84,YEL)+8
y=txt(im,'CARDÁPIO',W/2,y,150,WH)-10
y=txt(im,'DIGITAL!',W/2,y,150,YEL)
card(im,90,y+40,900,506,'topo.jpg',None,48,GOLD)
y=y+40+506+40
y=pill(im,W/2,y,'Acesse pelo link da bio',54,RED)
arrow(im,W/2,y+14,y+84)
sticker_slot(im,y+175,LINK,140,740)
foot(im);save(im,'story-01-cardapio-digital.jpg')

# 2 — peça pelo cardápio digital
im=bg(2);corner(im);lights(im,0,30)
y=txt(im,'PEÇA PELO',W/2,300,100,WH)
y=txt(im,'CARDÁPIO DIGITAL',W/2,y,92,YEL)
y=txt(im,'rápido, fácil e direto no WhatsApp',W/2,y+14,44,WH,'SemiBold')
for k,f in enumerate(['p_original-500.jpg','p_bt500-explosao.jpg','p_novmorango-500.jpg']):sq(im,f,50+k*340,y+60,320,36,WH,7)
y=y+60+320+50
y=pill(im,W/2,y,'Acesse pelo link',58,RED)
arrow(im,W/2,y+12,y+85)
sticker_slot(im,y+180,LINK,140,740)
foot(im);save(im,'story-02-peca-pelo-cardapio.jpg')

# 3 — estamos abertos
im=bg(3);corner(im);lights(im,0,30)
star(im,W/2,300,52)
y=txt(im,'ESTAMOS',W/2,360,120,WH)
y=txt(im,'ABERTOS!',W/2,y,170,YEL)
logo(im,W/2,y+30,620)
y=y+30+620+50
y=pill(im,W/2,y,'Peça agora pelo link da bio',50,RED)
sticker_slot(im,y+130,LINK,120,700)
foot(im);save(im,'story-03-estamos-abertos.jpg')

# 4 — aberto 24 horas, delivery e retirada
im=bg(4);corner(im);lights(im,0,30)
y=txt(im,'ABERTO',W/2,300,130,WH)
y=txt(im,'24 HORAS',W/2,y,170,YEL)
y=txt(im,'todos os dias, a qualquer hora',W/2,y+14,48,WH,'SemiBold')
logo(im,W/2,y+40,430)
yy=y+40+430+40
for t1,t2,ic in (('Delivery','Receba em casa',0),('Retirada','R. Joel Nunes Queiroz, 82',1)):
    shadow(im,(110,yy,970,yy+190),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((110,yy,970,yy+190),50,fill=(255,255,255,240))
    d.text((W/2-d.textlength(t1,font=F(64))/2,yy+22),t1,font=F(64),fill=(90,20,130));d.text((W/2-d.textlength(t2,font=F(36,'SemiBold'))/2,yy+115),t2,font=F(36,'SemiBold'),fill=(120,70,140));yy+=215
y=pill(im,W/2,yy+10,'Peça pelo link da bio',50,RED)
foot(im);save(im,'story-04-aberto-24-horas.jpg')

# 5 — garrafas 300 ml
im=bg(5);corner(im);lights(im,0,30)
y=txt(im,'AÇAÍ NA GARRAFA',W/2,290,96,YEL)
y=pill(im,W/2,y+16,'300 ml',50,GRN)
grid4(im,y+50,[('p_original-300.jpg','Original','R$ 11,90'),('p_morango-300.jpg','Morango','R$ 13,90'),('p_pacoca-300.jpg','Paçoca','R$ 13,90'),('p_nutella-300.jpg','Nutella','R$ 16,90')])
foot(im);save(im,'story-05-garrafas-300ml.jpg')

# 6 — garrafas 500 ml
im=bg(6);corner(im);lights(im,0,30)
y=txt(im,'AÇAÍ NA GARRAFA',W/2,290,96,YEL)
y=pill(im,W/2,y+16,'500 ml',50,GRN)
grid4(im,y+50,[('p_original-500.jpg','Original','R$ 15,90'),('p_morango-500.jpg','Morango','R$ 18,90'),('p_pacoca-500.jpg','Paçoca','R$ 18,90'),('p_nutella-500.jpg','Nutella','R$ 21,90')])
foot(im);save(im,'story-06-garrafas-500ml.jpg')

# 7 — batata gourmet
im=bg(7);corner(im);lights(im,0,30)
y=txt(im,'BATATA GOURMET',W/2,290,98,YEL)
y=txt(im,'todas acompanham ketchup e maionese',W/2,y+10,38,WH,'SemiBold')
yy=y+50
for nome,k,p3,p5 in (('Calabresa','calabresa',13.90,21.90),('Cheddar e bacon','cheddar',15.90,24.90),('Explosão HM','explosao',18.90,29.90)):
    shadow(im,(60,yy,1020,yy+370),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((60,yy,1020,yy+370),50,fill=(255,255,255,240))
    card(im,90,yy+30,310,310,'p_bt500-%s.jpg'%k,None,34,GOLD,6)
    d=ImageDraw.Draw(im);d.text((440,yy+36),nome,font=F(52),fill=(90,20,130))
    for j,(lab,pr) in enumerate((('300 g',p3),('500 g',p5))):
        y_=yy+135+j*95;d.rounded_rectangle((440,y_,600,y_+76),38,fill=GRN);d.text((520-d.textlength(lab,font=F(36))/2,y_+16),lab,font=F(36),fill=WH)
        d.text((625,y_+10),brl(pr),font=F(54),fill=(200,40,120))
    yy+=395
y=pill(im,W/2,yy+4,'Peça pelo link da bio',48,RED)
foot(im);save(im,'story-07-batata-gourmet.jpg')

# 8 — açaí na bacia, monte do seu jeito
im=bg(8);corner(im);lights(im,0,30)
y=txt(im,'MONTE DO',W/2,290,100,WH)
y=txt(im,'SEU JEITO',W/2,y,130,YEL)
y=txt(im,'açaí na bacia com seus acompanhamentos favoritos',W/2,y+12,38,WH,'SemiBold')
yy=y+50
for k,(f,tam,pr,ac) in enumerate((('p_bacia2-500.jpg','500 ml','R$ 14,90','até 4 acompanhamentos'),('p_bacia2-300.jpg','300 ml','R$ 12,50','até 2 acompanhamentos'))):
    x=60+k*500;sq(im,f,x,yy,460,40,WH,8);pill(im,x+230,yy+490,tam,44,GRN,px=30,py=10);txt(im,pr,x+230,yy+575,64,YEL);txt(im,ac,x+230,yy+665,30,WH,'SemiBold',False)
y=yy+740
shadow(im,(70,y,1010,y+170),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((70,y,1010,y+170),50,fill=(255,255,255,240))
d.text((W/2-d.textlength('Acompanhamentos',font=F(34))/2,y+20),'Acompanhamentos',font=F(34),fill=(200,40,120))
t_='Amendoim · Paçoca · Leite em pó · Leite condensado · Granola · Bis';f_=F(29,'SemiBold')
l1,l2='Amendoim · Paçoca · Leite em pó','Leite condensado · Granola · Bis'
d.text((W/2-d.textlength(l1,font=f_)/2,y+76),l1,font=f_,fill=(90,20,130));d.text((W/2-d.textlength(l2,font=f_)/2,y+120),l2,font=f_,fill=(90,20,130))
y=pill(im,W/2,y+210,'Adicione + sabor por R$ 2,00',44,RED)
foot(im);save(im,'story-08-bacia-monte-do-seu-jeito.jpg')

# 9 — novidade: bacia com creme
im=bg(9);corner(im);lights(im,0,30)
y=txt(im,'NOVIDADE',W/2,290,120,YEL)
y=txt(im,'NO CARDÁPIO',W/2,y,92,WH)
yy=y+40
for k,(tit,f5,f3) in enumerate((('Açaí na bacia + creme de morango','p_novmorango-500.jpg','p_novmorango.jpg'),('Açaí na bacia + creme de paçoca','p_npacoca-500.jpg','p_npacoca-300.jpg'))):
    y_=yy+k*525;shadow(im,(50,y_,1030,y_+495),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((50,y_,1030,y_+495),50,fill=(255,255,255,240))
    card(im,80,y_+30,435,435,f5,None,36,GOLD,6)
    d=ImageDraw.Draw(im);f_=F(40);tt=tit.replace(' + ',' +\n');d.multiline_text((545,y_+40),tt.replace('bacia +','bacia +'),font=f_,fill=(90,20,130),spacing=8)
    for j,(lab,pr) in enumerate((('500 ml','R$ 19,90'),('300 ml','R$ 14,99'))):
        yy_=y_+215+j*125;d.rounded_rectangle((545,yy_,705,yy_+76),38,fill=GRN);d.text((625-d.textlength(lab,font=F(36))/2,yy_+16),lab,font=F(36),fill=WH)
        d.text((730,yy_+8),pr,font=F(48),fill=(200,40,120))
y=yy+2*525+6
y=pill(im,W/2,y,'O creme e até 2 acompanhamentos',42,GRN)
y=pill(im,W/2,y+16,'Adicione + sabor por R$ 2,00',42,RED)
foot(im);save(im,'story-09-novidade-bacia-com-creme.jpg')

# 10 — como pedir
im=bg(10);corner(im);lights(im,0,30)
y=txt(im,'COMO PEDIR',W/2,300,120,YEL)
y=txt(im,'é fácil e rapidinho',W/2,y+8,54,WH,'SemiBold')
passos=[('1','Acesse o link da bio','Cardápio digital sempre atualizado'),('2','Escolha o que você quer','Garrafas, bacias e batata gourmet'),('3','Envie pelo WhatsApp','Seu pedido chega prontinho pra gente')]
yy=y+60
for n,t,s_ in passos:
    shadow(im,(80,yy,1000,yy+190),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((80,yy,1000,yy+190),50,fill=(255,255,255,240))
    d.ellipse((110,yy+35,230,yy+155),fill=RED);f=F(84);bb=d.textbbox((0,0),n,font=f);d.text((170-(bb[2]-bb[0])/2-bb[0],yy+95-(bb[3]-bb[1])/2-bb[1]),n,font=f,fill=WH)
    d.text((260,yy+36),t,font=F(46),fill=(90,20,130));d.text((260,yy+110),s_,font=F(33,'Medium'),fill=(120,70,140));yy+=225
sticker_slot(im,yy+110,LINK,140,720)
for k,x in zip(['p_nutella-500.jpg','p_bt300-calabresa.jpg','p_bacia2-500.jpg'],[90,400,710]):sq(im,k,x,yy+235,280,34,GOLD,7)
foot(im);save(im,'story-10-como-pedir.jpg')
