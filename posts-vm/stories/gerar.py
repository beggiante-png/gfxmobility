# Stories 1080x1920 do VM Açaí de Garrafa + Brownies. Rodar: python3 gerar.py
# Fotos: fotos/ = fotos quadradas do cardápio do site, topo.jpg = banner, logo.png
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os,math,random,json
H=os.path.dirname(os.path.abspath(__file__));FO=H+'/fotos/'
W,HH=1080,1920
INTER='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def F(s,w='ExtraBold'):return ImageFont.truetype(INTER%w,s)
YEL=(255,214,0);WH=(255,255,255);RED=(160,90,30);GRN=(70,20,120);GOLD=(255,200,60);PINK=(255,120,190)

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
def foot(im,y=1850):txt(im,'@acaidegarrafa.delivery  ·  WhatsApp (24) 99832-4675',W/2,y,32,WH,'SemiBold',False)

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
def linha(im,yy,foto,nome,pr,desc,h=340):
    d=caixa(im,yy,h);card(im,88,yy+28,h-56,h-56,foto,None,30,GOLD,6)
    d=ImageDraw.Draw(im);x=88+h-56+36
    d.text((x,yy+34),nome,font=F(46),fill=(90,40,20));d.text((x,yy+105),pr,font=F(76),fill=(190,40,100))
    for i,l_ in enumerate(desc):d.text((x,yy+205+i*42),l_,font=F(30,'SemiBold'),fill=(120,80,70))

# 1 — agora temos cardápio digital
im=bg2(1);deco(im)
logo(im,W/2,240,170)
y=txt(im,'AGORA TEMOS',W/2,430,84,YEL)+8
y=txt(im,'CARDÁPIO',W/2,y,150,WH)-10
y=txt(im,'DIGITAL!',W/2,y,150,YEL)
card(im,90,y+40,900,506,'topo.jpg',None,48,GOLD)
y=y+40+506+40
y=pill(im,W/2,y,'Acesse pelo link da bio',54,RED)
arrow(im,W/2,y+14,y+84)
sticker_slot(im,y+175,LINK,140,740)
foot(im);save(im,'story-1-cardapio-digital.jpg')

# 2 — peça pelo cardápio digital
im=bg2(2);deco(im)
y=txt(im,'PEÇA PELO',W/2,300,100,WH)
y=txt(im,'CARDÁPIO DIGITAL',W/2,y,92,YEL)
y=txt(im,'açaí de garrafa, brownies e muito mais',W/2,y+14,44,WH,'SemiBold')
for k,f in enumerate(['p_acai-nutella-2.jpg','p_brownie-doce.jpg','p_copo-380.jpg']):sq(im,f,50+k*340,y+60,320,36,WH,7)
y=y+60+320+50
y=pill(im,W/2,y,'Acesse pelo link',58,RED)
arrow(im,W/2,y+12,y+85)
sticker_slot(im,y+180,LINK,140,740)
foot(im);save(im,'story-2-peca-pelo-cardapio.jpg')

# 3 — açaí de garrafa
im=bg2(3);deco(im)
y=txt(im,'AÇAÍ DE GARRAFA',W/2,290,96,YEL)
y=pill(im,W/2,y+14,'300 ml · R$ 18,00',50,RED)
yy=y+40
AC=[('p_acai-natural-2.jpg','Natural'),('p_acai-zero-lactose-2.jpg','Zero lactose'),('p_acai-pacoca-2.jpg','Paçoca'),('p_acai-nutella-2.jpg','Nutella'),('p_acai-ovomaltine-2.jpg','Ovomaltine')]
for i_,(f,n) in enumerate(AC[:3]):
    x=60+i_*330;sq(im,f,x,yy,300,34,WH,7);txt(im,n,x+150,yy+316,32,WH,'ExtraBold')
for i_,(f,n) in enumerate(AC[3:]):
    x=70+i_*500;y_=yy+420;sq(im,f,x,y_,440,40,WH,8);txt(im,n,x+220,y_+456,38,WH,'ExtraBold')
y=pill(im,W/2,yy+960,'Peça pelo link da bio',48,RED)
foot(im);save(im,'story-3-acai-de-garrafa.jpg')

# 4 — brownies
im=bg2(4);deco(im)
y=txt(im,'BROWNIES',W/2,290,120,YEL)
y=txt(im,'feitos com amor em cada pedaço',W/2,y+6,44,WH,'SemiBold')
yy=y+40
for f,n,p_,desc in (('p_brownie-tradicional.jpg','Tradicional','R$ 3,00',['Crocante por fora,','macio por dentro']),('p_brownie-doce.jpg','Doce de Leite','R$ 12,00',['Recheio cremoso','de doce de leite']),('p_brownie-nutella.jpg','Nutella','R$ 12,00',['Recheio de Nutella','e cobertura cremosa'])):
    linha(im,yy,f,n,p_,desc,340);yy+=362
y=pill(im,W/2,yy+4,'Peça pelo link da bio',46,RED)
foot(im);save(im,'story-4-brownies.jpg')

# 5 — copo da felicidade e potes
im=bg2(5);deco(im)
y=txt(im,'COPO DA FELICIDADE',W/2,290,80,YEL)
y=txt(im,'e potes de bolo de brownie',W/2,y+6,48,WH,'SemiBold')
yy=y+40
for f,n,p_,desc in (('p_copo-380.jpg','Copo da Felicidade','R$ 20,00',['380 ml']),('p_pote-300.jpg','Pote de brownie','R$ 15,00',['300 ml']),('p_pote-250.jpg','Pote de brownie','R$ 12,00',['250 ml'])):
    linha(im,yy,f,n,p_,desc,330);yy+=350
y=pill(im,W/2,yy+4,'Ovomaltine · Ninho com Nutella · Doce de leite',34,GRN,px=30,py=14)
y=pill(im,W/2,y+16,'Peça pelo link da bio',44,RED)
foot(im);save(im,'story-5-copo-e-potes.jpg')

# 6 — brownie tradicional por R$ 3
im=bg2(6);deco(im)
y=txt(im,'BROWNIE',W/2,290,120,WH)
y=txt(im,'TRADICIONAL',W/2,y,110,YEL)
sq(im,'p_brownie-tradicional.jpg',140,y+50,800,60,WH,10)
y=y+50+800+60
y=pill(im,W/2,y,'por apenas R$ 3,00',68,RED)
y=txt(im,'o clássico que todo mundo ama!',W/2,y+30,44,WH,'SemiBold')
foot(im);save(im,'story-6-brownie-tradicional.jpg')

# 7 — presentes, festas, sob encomenda
im=bg2(7);deco(im)
y=txt(im,'PERFEITO PARA',W/2,290,84,WH)
y=txt(im,'PRESENTES E FESTAS',W/2,y,84,YEL)
y=txt(im,'café da tarde e ocasiões especiais',W/2,y+10,44,WH,'SemiBold')
for k,f in enumerate(['p_brownie-nutella.jpg','p_pote-300.jpg','p_brownie-doce.jpg']):sq(im,f,50+k*340,y+60,320,36,WH,7)
y=y+60+320+50
y=pill(im,W/2,y,'Feito sob encomenda',54,GRN)
y=pill(im,W/2,y+24,'Peça pelo link da bio',50,RED)
sticker_slot(im,y+130,LINK,130,720)
foot(im);save(im,'story-7-presentes-e-festas.jpg')

# 8 — como pedir
im=bg2(8);deco(im)
y=txt(im,'COMO PEDIR',W/2,300,120,YEL)
y=txt(im,'é fácil e rapidinho',W/2,y+8,54,WH,'SemiBold')
passos=[('1','Acesse o link da bio','Cardápio digital sempre atualizado'),('2','Escolha o que você quer','Açaí de garrafa, brownies e potes'),('3','Envie pelo WhatsApp','Seu pedido chega prontinho pra gente')]
yy=y+60
for n,t,s_ in passos:
    shadow(im,(80,yy,1000,yy+190),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((80,yy,1000,yy+190),50,fill=(255,255,255,240))
    d.ellipse((110,yy+35,230,yy+155),fill=RED);f=F(84);bb=d.textbbox((0,0),n,font=f);d.text((170-(bb[2]-bb[0])/2-bb[0],yy+95-(bb[3]-bb[1])/2-bb[1]),n,font=f,fill=WH)
    d.text((260,yy+36),t,font=F(46),fill=(90,40,20));d.text((260,yy+110),s_,font=F(33,'Medium'),fill=(120,80,70));yy+=225
sticker_slot(im,yy+110,LINK,140,720)
for k,x in zip(['p_acai-natural-2.jpg','p_brownie-doce.jpg','p_copo-380.jpg'],[90,400,710]):sq(im,k,x,yy+235,280,34,GOLD,7)
foot(im);save(im,'story-8-como-pedir.jpg')

# 9 — estamos abertos (logo da loja)
im=bg2(9);deco(im)
y=txt(im,'ESTAMOS',W/2,330,120,WH)
y=txt(im,'ABERTOS!',W/2,y,170,YEL)
logo(im,W/2,y+30,600)
y=y+30+600+50
y=pill(im,W/2,y,'Faça seu pedido pelo link da bio',46,RED)
sticker_slot(im,y+130,LINK,120,700)
foot(im);save(im,'story-9-estamos-abertos.jpg')

# 10 — estamos encerrando (logo da loja, sem convite para pedir)
im=bg2(10);deco(im)
y=txt(im,'ESTAMOS',W/2,300,110,WH)
y=txt(im,'ENCERRANDO',W/2,y,140,YEL)
y=txt(im,'por hoje!',W/2,y,100,WH)
y=pill(im,W/2,y+30,'Obrigado pela preferência!',50,GRN)
logo(im,W/2,y+40,520)
yy=y+40+520+50
shadow(im,(110,yy,970,yy+200),50,10,14,110);d=ImageDraw.Draw(im);d.rounded_rectangle((110,yy,970,yy+200),50,fill=(255,255,255,240))
for t_,sz,fw,dy,col in (('Amanhã voltamos!',64,'ExtraBold',32,(90,40,20)),('Açaí, brownies e muito carinho',34,'SemiBold',125,(120,80,70))):
    f_=F(sz,fw);d.text((W/2-d.textlength(t_,font=f_)/2,yy+dy),t_,font=f_,fill=col)
foot(im);save(im,'story-10-estamos-encerrando.jpg')

# 11 — já fez o seu pedido hoje?
im=bg2(11);deco(im)
y=txt(im,'JÁ FEZ O SEU',W/2,300,100,WH)
y=txt(im,'PEDIDO HOJE?',W/2,y,120,YEL)
y=txt(im,'açaí gelado ou brownie recheado',W/2,y+12,44,WH,'SemiBold')
for k,f in enumerate(['p_acai-ovomaltine-2.jpg','p_brownie-nutella.jpg','p_pote-300.jpg']):sq(im,f,50+k*340,y+60,320,36,WH,7)
y=y+60+320+50
y=pill(im,W/2,y,'Peça pelo link da bio',54,RED)
arrow(im,W/2,y+12,y+85)
sticker_slot(im,y+180,LINK,140,740)
foot(im);save(im,'story-11-ja-fez-seu-pedido.jpg')
