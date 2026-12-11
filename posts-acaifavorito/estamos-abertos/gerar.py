# Stories 1080x1920 do Favorito Açaí no estilo "Estamos abertos" (com espaço para o link do cardápio).
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,os,random
H=os.path.dirname(os.path.abspath(__file__))
LOGO=os.path.abspath(H+'/../../pendente-publicar/acaifavorito/alterados/.vercel/output/static/fotos/logo.png')
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,Hh=1080,1920;YEL=(255,214,0);WH=(255,255,255);DK=(22,16,24);PUR=(110,20,200)
def F(s):return ImageFont.truetype(FB,s)
def cond(txt,size,fill,sx=0.74):
    f=F(size);t=Image.new('RGBA',(int(f.getlength(txt))+20,int(size*1.4)),(0,0,0,0));ImageDraw.Draw(t).text((10,0),txt,font=f,fill=fill)
    bb=t.getbbox();t=t.crop(bb);return t.resize((max(1,int(t.width*sx)),t.height),Image.LANCZOS)
def bg():
    im=Image.new('RGB',(W,Hh));d=ImageDraw.Draw(im)
    for y in range(Hh):
        k=y/Hh;d.line((0,y,W,y),fill=(int(95-30*k),int(14+4*k),int(185-40*k)))
    # diagonais
    ov=Image.new('RGBA',(W,Hh),(0,0,0,0));o=ImageDraw.Draw(ov)
    for i in range(-3,8):o.polygon([(i*260,0),(i*260+90,0),(i*260+90+900,Hh),(i*260+900,Hh)],fill=(255,255,255,10))
    return Image.alpha_composite(im.convert('RGBA'),ov)
def ghost(im,word):
    t=cond(word,520,(255,255,255,22),0.62);t=t.rotate(0);im.alpha_composite(t,((W-t.width)//2,120))
def berry(im,x,y,r):
    s=r*4;t=Image.new('RGBA',(s,s),(0,0,0,0));d=ImageDraw.Draw(t);c=s//2
    d.ellipse((c-r,c-r,c+r,c+r),fill=(28,14,40,255));d.ellipse((c-r*0.85,c-r*0.85,c+r*0.5,c+r*0.5),fill=(55,30,80,255))
    d.ellipse((c-r*0.55,c-r*0.65,c-r*0.1,c-r*0.25),fill=(235,225,255,255));d.ellipse((c+r*0.2,c+r*0.35,c+r*0.5,c+r*0.6),fill=(90,60,130,255))
    t=t.filter(ImageFilter.GaussianBlur(1));sh=Image.new('RGBA',(s,s),(0,0,0,0));ImageDraw.Draw(sh).ellipse((c-r+10,c-r+22,c+r+10,c+r+22),fill=(0,0,0,70));sh=sh.filter(ImageFilter.GaussianBlur(10))
    im.alpha_composite(sh,(x-c,y-c));im.alpha_composite(t,(x-c,y-c))
def straw(im,x,y,r,ang=0):
    s=r*4;t=Image.new('RGBA',(s,s),(0,0,0,0));d=ImageDraw.Draw(t);c=s//2
    d.ellipse((c-r,c-int(r*0.8),c+r,c+int(r*0.8)),fill=(235,50,75,255));d.ellipse((c-r*0.8,c-r*0.62,c+r*0.8,c+r*0.62),fill=(255,150,160,255));d.ellipse((c-r*0.5,c-r*0.38,c+r*0.5,c+r*0.38),fill=(255,225,225,255))
    for k in range(10):
        a=k*math.pi/5;d.line((c+math.cos(a)*r*0.2,c+math.sin(a)*r*0.15,c+math.cos(a)*r*0.7,c+math.sin(a)*r*0.55),fill=(255,110,125,255),width=4)
    t=t.rotate(ang);im.alpha_composite(t,(x-c,y-c))
def fruits(im,seed=1):
    random.seed(seed)
    for (x,y,r) in [(150,200,62),(70,520,50),(990,1640,66),(1030,1760,46)]:berry(im,x,y,r)
    for (x,y,r,a) in [(980,170,78,20),(70,1700,70,-25),(160,1830,46,40)]:straw(im,x,y,r,a)
def warn(im,cx,cy,s=300):
    t=Image.new('RGBA',(s*2,s*2),(0,0,0,0));d=ImageDraw.Draw(t);c=s
    pts=[(c,c-s*0.62),(c+s*0.62,c+s*0.45),(c-s*0.62,c+s*0.45)]
    for k,col,sc in [(0,(28,22,30,255),1.0),(1,(255,150,0,255),0.86),(2,(255,190,30,255),0.7)]:
        p=[(c+(x-c)*sc,c+(y-c)*sc) for x,y in pts];d.polygon(p,fill=col);d.line(p+[p[0]],fill=col,width=int(70*sc) if k==0 else 40,joint='curve')
    d.rounded_rectangle((c-22,c-s*0.3,c+22,c+s*0.12),20,fill=(40,25,25,255));d.ellipse((c-26,c+s*0.2,c+26,c+s*0.2+52),fill=(40,25,25,255))
    sh=Image.new('RGBA',t.size,(0,0,0,0));ImageDraw.Draw(sh).polygon([(x,y+30) for x,y in pts],fill=(0,0,0,90));sh=sh.filter(ImageFilter.GaussianBlur(14))
    im.alpha_composite(sh,(cx-c,cy-c));im.alpha_composite(t,(cx-c,cy-c))
def box(im,lines,y0,sizes,fills=None,pad=44):
    ts=[cond(l,s,(255,255,255,255) if not fills else fills[i]) for i,(l,s) in enumerate(zip(lines,sizes))]
    ts=[x if x.width<=800 else x.resize((800,int(x.height*800/x.width)),Image.LANCZOS) for x in ts]
    wmax=max(t.width for t in ts);h=sum(t.height for t in ts)+14*(len(ts)-1)+pad*2;w=min(W-120,wmax+pad*3)
    x0=(W-w)//2;d=ImageDraw.Draw(im);sh=Image.new('RGBA',(W,Hh),(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle((x0,y0+16,x0+w,y0+h+16),52,fill=(0,0,0,110));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d.rounded_rectangle((x0,y0,x0+w,y0+h),52,fill=DK);y=y0+pad
    for t in ts:im.alpha_composite(t,((W-t.width)//2,y));y+=t.height+14
    return y0+h
def pill(im,text,y,arrow=True):
    f=F(46);tw=f.getlength(text);w=int(tw+(130 if arrow else 70));x0=(W-w)//2;d=ImageDraw.Draw(im)
    d.rounded_rectangle((x0,y,x0+w,y+104),52,fill=WH)
    tx=x0+35
    if arrow:
        d.ellipse((x0+14,y+12,x0+94,y+92),fill=(100,20,190));d.line((x0+54,y+30,x0+54,y+68),fill=WH,width=7);d.line((x0+38,y+54,x0+54,y+70),fill=WH,width=7);d.line((x0+70,y+54,x0+54,y+70),fill=WH,width=7);tx=x0+112
    d.text((tx,y+52),text,font=f,fill=(95,20,185),anchor='lm');return y+104
def linkbar(im,y,label='ESPAÇO PARA O LINK DO CARDÁPIO'):
    d=ImageDraw.Draw(im);x0,x1=140,W-140
    d.rounded_rectangle((x0,y,x1,y+120),60,fill=WH)
    d.rounded_rectangle((x0+10,y+10,x1-10,y+110),50,outline=(150,110,210),width=3)
    d.text((W//2,y+60),label,font=F(30),fill=(120,90,170),anchor='mm');return y+120
def wapp(im,y,num='11 98166-1352'):
    f=F(58);w=int(f.getlength(num))+150;x0=(W-w)//2;d=ImageDraw.Draw(im)
    d.rounded_rectangle((x0,y,x0+w,y+100),28,fill=(60,10,120),outline=YEL,width=4);d.text((x0+34,y+50),num,font=f,fill=YEL,anchor='lm')
    cx=x0+w-60;d.ellipse((cx-34,y+16,cx+34,y+84),fill=YEL);d.ellipse((cx-17,y+33,cx+17,y+67),outline=(60,10,120),width=6);return y+100
def mascot(im,y,src=None,S=340):
    lg=(src or Image.open(LOGO)).convert('RGB').resize((S,S),Image.LANCZOS);m=Image.new('L',(S,S),0);ImageDraw.Draw(m).ellipse((0,0,S-1,S-1),fill=255)
    R=S+40;ring=Image.new('RGBA',(R,R),(0,0,0,0));ImageDraw.Draw(ring).ellipse((0,0,R-1,R-1),fill=YEL)
    im.alpha_composite(ring,((W-R)//2,y));im.paste(lg,((W-S)//2,y+20),m)
    if src is not None:
        d=ImageDraw.Draw(im);f=F(30);t='imagem ilustrativa';tw=int(f.getlength(t))+56;cx=W//2;yy=y+20+S-92
        ov=Image.new('RGBA',(W,Hh),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((cx-tw//2,yy,cx+tw//2,yy+58),29,fill=(20,10,30,215));im.alpha_composite(ov)
        d.text((cx,yy+29),t,font=f,fill=(255,255,255),anchor='mm')
def make(name,word,top,lines,sizes,sub=None,subline=None,wa=True,icon='warn',foto=None):
    im=bg();ghost(im,word);fruits(im)
    if icon=='warn':warn(im,W//2,330)
    else:
        d=ImageDraw.Draw(im);d.ellipse((W//2-170,170,W//2+170,510),fill=(28,22,30));d.ellipse((W//2-150,190,W//2+150,490),fill=YEL)
        tt=cond(icon,140,(40,20,60,255),0.85);tt=tt if tt.width<=260 else tt.resize((260,int(tt.height*260/tt.width)),Image.LANCZOS);im.alpha_composite(tt,((W-tt.width)//2,340-tt.height//2))
    y=box(im,lines,560,sizes)
    if sub:y=pill(im,sub,y+18)
    if subline:
        t=cond(subline,70,(255,255,255,255),0.8);im.alpha_composite(t,((W-t.width)//2,y+30));y+=30+t.height
    y=linkbar(im,y+34)
    if wa:y=wapp(im,y+34)
    mascot(im,min(Hh-(480 if foto else 420),y+40),foto,440 if foto else 340)
    im.convert('RGB').save(os.path.join(H,name),quality=92)
def foto(n,box):
    return Image.open(H+'/fotos/'+n).convert('RGB').crop(box)
MARACUJA=foto('garrafa_maracuja.jpg',(500,20,1220,740))
MORANGO=foto('garrafa_morango.jpg',(320,10,1060,750))
make('01-estamos-abertos.jpg','AVISO',0,['ESTAMOS','ABERTOS'],[250,250],sub='faça já seu pedido')
make('02-estamos-fechados.jpg','AVISO',0,['ESTAMOS','FECHADOS'],[240,240],subline='voltamos amanhã às 11h')
make('03-peca-pelo-link.jpg','CARDÁPIO',0,['PEÇA PELO','LINK'],[200,300],sub='cardápio digital',icon='LINK')
make('04-garrafa-500ml.jpg','500 ML',0,['QUALQUER SABOR','GARRAFA 500 ML'],[170,170],subline='por apenas R$ 25 · peça pelo link',icon='500 ml',foto=MARACUJA)
make('05-sete-sabores.jpg','SABORES',0,['7 SABORES','GARRAFA 300 ML'],[220,170],subline='R$ 20 cada · escolha o seu',icon='R$ 20',foto=MORANGO)
make('06-aberto-terca-a-domingo.jpg','HORÁRIO',0,['TERÇA A DOMINGO','11H ÀS 23H'],[170,200],subline='Bragança Paulista · delivery',icon='11h')
make('07-fidelidade-10-pedidos.jpg','GRÁTIS',0,['A CADA 10 PEDIDOS','GANHE 1 GARRAFA'],[160,170],subline='300 ml grátis · peça pelo link',icon='10x',foto=MORANGO)
