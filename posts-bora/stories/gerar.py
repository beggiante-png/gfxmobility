# Stories 1080x1920 do Bora de Açaí. Rodar: python3 gerar.py
# Fotos: fotos/ = fotos quadradas do cardápio do site, topo.jpg = banner, logo.png
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os,math,random,json
H=os.path.dirname(os.path.abspath(__file__));FO=H+'/fotos/'
W,HH=1080,1920
INTER='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def F(s,w='ExtraBold'):return ImageFont.truetype(INTER%w,s)
YEL=(255,214,0);WH=(255,255,255);RED=(214,96,16);GRN=(70,20,120);GOLD=(255,200,60);PINK=(255,120,190)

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
def foot(im,y=1850):txt(im,'@bora_de_acai_1806  ·  WhatsApp (27) 99500-7259',W/2,y,32,WH,'SemiBold',False)

# ---------- fundo sem tema de Natal: roxo com brilhos suaves, moldura dourada fina e jabuticabas nos cantos
def bg2(seed=0):
    im=Image.new('RGB',(W,HH));d=ImageDraw.Draw(im)
    for y in range(HH):
        k=y/HH;d.line((0,y,W,y),fill=(int(92-46*k),int(18-6*k),int(130-62*k)))
    im=im.convert('RGBA');ov=Image.new('RGBA',(W,HH),(0,0,0,0));o=ImageDraw.Draw(ov);r=random.Random(seed)
    for _ in range(14):   # bokeh
        x,y,s_=r.randint(0,W),r.randint(0,HH),r.randint(40,130);c=r.choice([(255,214,0),(190,90,220),(255,255,255)]);o.ellipse((x-s_,y-s_,x+s_,y+s_),fill=c+(r.randint(14,34),))
    ov=ov.filter(ImageFilter.GaussianBlur(10));im=Image.alpha_composite(im,ov)
    d=ImageDraw.Draw(im);d.rounded_rectangle((26,26,W-26,HH-26),46,outline=(255,214,0,150),width=4)
    d.rounded_rectangle((40,40,W-40,HH-40),38,outline=(255,214,0,60),width=2)
    return im
def folha(im,x,y,L,ang):
    d=ImageDraw.Draw(im);a=math.radians(ang);pts=[]
    for t in range(0,181,15):
        u=math.radians(t);px=(L/2)*(1-math.cos(u));py=(L*0.18)*math.sin(u)
        pts.append((x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a)))
    for t in range(180,361,15):
        u=math.radians(t);px=(L/2)*(1-math.cos(u));py=(L*0.18)*math.sin(u)
        pts.append((x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a)))
    d.polygon(pts,fill=(40,140,70));
def jabu(im,x,y,r):
    d=ImageDraw.Draw(im);d.ellipse((x-r,y-r,x+r,y+r),fill=(34,10,56),outline=(120,60,160),width=3);d.ellipse((x-r*.55,y-r*.65,x-r*.15,y-r*.3),fill=(255,255,255,120))
def deco(im):   # cacho de jabuticabas com folhas no canto superior esquerdo, espelhado no direito
    L=Image.new('RGBA',(330,300),(0,0,0,0))
    folha(L,70,150,150,-35);folha(L,70,150,130,25)
    for dx,dy,r in ((90,100,34),(150,140,29),(80,165,27),(140,85,23)):jabu(L,dx,dy,r)
    im.alpha_composite(L,(40,40));im.alpha_composite(L.transpose(Image.FLIP_LEFT_RIGHT),(W-40-330,40))
LINK='COLE O LINK AQUI'
def sq(im,name,x,y,w,r=44,border=GOLD,bw=8):card(im,x,y,w,w,name,None,r,border,bw)
def brl(v):return ('R$ %.2f'%v).replace('.',',')
def caixa(im,y,h,x0=60,x1=1020):
    shadow(im,(x0,y,x1,y+h),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((x0,y,x1,y+h),50,fill=(255,255,255,240));return d

SAB=[('ninho-morango','Creme de Ninho + morango'),('pacoca-ninho','Paçoca + Ninho'),('morango-leite','Morango + leite em pó'),('maracuja','Maracujá')]
def P3(k):return 'p_%s-300.jpg'%k
def P5(k):return 'p_%s-500.jpg'%k
def grade(im,y,fn,size,gap,nomes=True):
    # 2x2 de fotos com nome embaixo
    for i_,(k,n) in enumerate(SAB):
        x=60+(i_%2)*(size+gap);y_=y+(i_//2)*(size+gap+(70 if nomes else 0))
        sq(im,fn(k),x,y_,size,36,WH,7)
        if nomes:txt(im,n,x+size//2,y_+size+14,32,WH,'ExtraBold')
    return y+2*(size+gap+(70 if nomes else 0))
def logo_ban(im,y):
    b=Image.open(FO+'banner.jpg').convert('RGB');w=940;h=int(b.height*w/b.width);b=b.resize((w,h),Image.LANCZOS)
    shadow(im,(70,y,70+w,y+h),40,12,16,110);m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),40,fill=255)
    d=ImageDraw.Draw(im);d.rounded_rectangle((60,y-10,70+w+10,y+h+10),48,fill=YEL);im.paste(b,(70,y),m);return y+h

# 1 — cardápio digital
im=bg2(1);deco(im)
y=txt(im,'AGORA TEMOS',W/2,300,84,YEL);y=txt(im,'CARDÁPIO',W/2,y+4,130,WH);y=txt(im,'DIGITAL!',W/2,y,150,YEL)
logo(im,W/2,y+30,300);y=y+30+300+30
for i_,k in enumerate(['ninho-morango','pacoca-ninho','maracuja']):sq(im,P5(k) if i_==1 else P3(k),50+i_*340,y,310,36,WH,7)
y=y+310
y=pill(im,W/2,y+60,'Acesse pelo link da bio',50,RED);arrow(im,W/2,y+10,y+90);sticker_slot(im,y+190,LINK,140,740)
foot(im);save(im,'story-1-cardapio-digital.jpg')

# 2 — peça pelo cardápio
im=bg2(2);deco(im)
y=txt(im,'PEÇA PELO',W/2,310,100,WH);y=txt(im,'CARDÁPIO DIGITAL',W/2,y,100,YEL);y=txt(im,'rápido, fácil e direto no WhatsApp',W/2,y+10,38,WH,'SemiBold')
for i_,k in enumerate(['ninho-morango','pacoca-ninho','maracuja']):sq(im,P3(k),50+i_*340,y+60,310,36,WH,7)
y=y+60+310+60
y=pill(im,W/2,y,'Acesse pelo link da bio',50,RED);arrow(im,W/2,y+10,y+90);sticker_slot(im,y+190,LINK,140,740)
foot(im);save(im,'story-2-peca-pelo-cardapio.jpg')

# 3 — 300 ml
im=bg2(3);deco(im)
y=txt(im,'GARRAFINHA',W/2,290,112,YEL);y=pill(im,W/2,y+14,'300 ml · R$ 15,00',56,RED)
y=grade(im,y+50,P3,440,40)
pill(im,W/2,y+10,'Peça pelo link da bio',48,RED);foot(im);save(im,'story-3-garrafinha-300.jpg')

# 4 — 500 ml
im=bg2(4);deco(im)
y=txt(im,'GARRAFA GRANDE',W/2,290,104,YEL);y=pill(im,W/2,y+14,'500 ml · R$ 18,00',56,RED)
y=grade(im,y+50,P5,440,40)
pill(im,W/2,y+10,'Peça pelo link da bio',48,RED);foot(im);save(im,'story-4-garrafa-500.jpg')

# 5 — qual tamanho
im=bg2(5);deco(im)
y=txt(im,'QUAL É O SEU',W/2,300,90,WH);y=txt(im,'TAMANHO?',W/2,y,150,YEL)
for i_,(f,t,p) in enumerate([(P3('ninho-morango'),'300 ml','R$ 15,00'),(P5('pacoca-ninho'),'500 ml','R$ 18,00')]):
    x=60+i_*500;sq(im,f,x,y+60,440,40,WH,8);yy=y+60+440+30
    yy=txt(im,t,x+220,yy,58,WH);pill(im,x+220,yy+20,p,52,RED)
y=y+60+440+30+58+20+110+60
pill(im,W/2,y,'Peça pelo link da bio',50,RED);arrow(im,W/2,y+130,y+200);sticker_slot(im,y+300,LINK,140,740)
foot(im);save(im,'story-5-qual-tamanho.jpg')

# 6 — estamos abertos
im=bg2(6);deco(im)
y=txt(im,'ESTAMOS',W/2,300,120,WH);y=txt(im,'ABERTOS!',W/2,y,190,YEL)
logo(im,W/2,y+40,520);y=y+40+520+40
y=txt(im,'todos os dias, das 12h às 22h',W/2,y,48,WH,'SemiBold')
y=pill(im,W/2,y+40,'Delivery e retirada',50,GRN)
y=pill(im,W/2,y+30,'Peça pelo link da bio',48,RED);sticker_slot(im,y+130,LINK,120,700)
foot(im);save(im,'story-6-estamos-abertos.jpg')

# 7 — estamos encerrando
im=bg2(7);deco(im)
y=txt(im,'ESTAMOS',W/2,300,110,WH);y=txt(im,'ENCERRANDO',W/2,y,122,YEL);y=txt(im,'por hoje!',W/2,y,100,WH)
y=pill(im,W/2,y+30,'Obrigado pela preferência!',50,GRN)
logo(im,W/2,y+40,520);yy=y+40+520+50
d=caixa(im,yy,200,110,970)
for t_,sz,fw,dy,col in (('Amanhã voltamos às 12h!',60,'ExtraBold',32,(90,40,120)),('Açaí gelado, cremoso e cheio de sabor',34,'SemiBold',120,(120,80,110))):
    f_=F(sz,fw);d.text((W/2-d.textlength(t_,font=f_)/2,yy+dy),t_,font=f_,fill=col)
foot(im);save(im,'story-7-estamos-encerrando.jpg')

# 8 — já fez o pedido hoje
im=bg2(8);deco(im)
y=txt(im,'JÁ FEZ O SEU',W/2,300,100,WH);y=txt(im,'PEDIDO HOJE?',W/2,y,120,YEL);y=txt(im,'açaí gelado na garrafinha',W/2,y+12,44,WH,'SemiBold')
for i_,k in enumerate(['morango-leite','ninho-morango','pacoca-ninho']):sq(im,P5(k) if i_==1 else P3(k),50+i_*340,y+60,310,36,WH,7)
y=y+60+310+50
y=pill(im,W/2,y,'Peça pelo link da bio',54,RED);arrow(im,W/2,y+12,y+85);sticker_slot(im,y+180,LINK,140,740)
foot(im);save(im,'story-8-ja-fez-seu-pedido.jpg')

# 9 — como pedir
im=bg2(9);deco(im)
y=txt(im,'COMO PEDIR',W/2,300,130,YEL);y=txt(im,'é fácil e rapidinho',W/2,y,48,WH,'SemiBold')
yy=y+60
for n_,(a,b_) in enumerate([('Acesse o link da bio','Cardápio digital sempre atualizado'),('Escolha o seu açaí','300 ml por R$ 15,00 ou 500 ml por R$ 18,00'),('Envie pelo WhatsApp','Seu pedido chega prontinho pra gente')]):
    d=caixa(im,yy,170,70,1010);d.ellipse((100,yy+25,220,yy+145),fill=RED);f1=F(70);d.text((160-d.textlength(str(n_+1),font=f1)/2,yy+38),str(n_+1),font=f1,fill=WH)
    d.text((255,yy+30),a,font=F(48),fill=(70,20,120));d.text((255,yy+102),b_,font=F(30,'SemiBold'),fill=(120,80,110));yy+=200
sticker_slot(im,yy+90,LINK,140,740)
for i_,k in enumerate(['ninho-morango','pacoca-ninho','maracuja']):sq(im,P3(k),60+i_*335,yy+210,300,34,WH,7)
foot(im);save(im,'story-9-como-pedir.jpg')
