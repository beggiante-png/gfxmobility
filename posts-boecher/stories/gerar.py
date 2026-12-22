# Stories 1080x1920 do Boecher Desbloqueios (Espera Feliz-MG). Rodar: python3 gerar.py
# Fotos: fotos/p_<sabor>-<tamanho>-3.jpg = fotos quadradas do cardápio, topo.jpg = banner, logo.png
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os,math,random,json
H=os.path.dirname(os.path.abspath(__file__));FO=H+'/fotos/'
W,HH=1080,1920
INTER='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def F(s,w='ExtraBold'):return ImageFont.truetype(INTER%w,s)
YEL=(216,178,91);WH=(255,255,255);RED=(31,185,127);GRN=(24,120,64);GOLD=(255,200,60);PINK=(255,120,190)

def bg(seed=0):
    im=Image.new('RGB',(W,HH));d=ImageDraw.Draw(im)
    for y in range(HH):
        k=y/HH;d.line((0,y,W,y),fill=(int(7+6*k),int(7+36*k),int(10+30*k)))
    im=im.convert('RGBA');ov=Image.new('RGBA',(W,HH),(0,0,0,0));o=ImageDraw.Draw(ov)
    for i in range(-3,8):o.polygon([(i*260,0),(i*260+90,0),(i*260+990,HH),(i*260+900,HH)],fill=(216,178,91,10))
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
    f=F(46);bb=d.textbbox((0,0),label,font=f);d.text((W/2-(bb[2]-bb[0])/2-bb[0],cy-(bb[3]-bb[1])/2-bb[1]),label,font=f,fill=(10,80,55))
def arrow(im,cx,y0,y1,c=YEL):
    d=ImageDraw.Draw(im);d.line((cx,y0,cx,y1-10),fill=c,width=14);d.polygon([(cx-34,y1-40),(cx+34,y1-40),(cx,y1+10)],fill=c)

def save(im,n):im.convert('RGB').save(H+'/'+n,quality=92,optimize=True);print(n)
FOO='@boecherphoness  ·  WhatsApp (32) 99804-9354'
LINK='COLE O LINK AQUI'
GREEN=(52,227,160);DK=(10,10,14)
def foot(im,y=1850):txt(im,FOO,W/2,y,32,WH,'SemiBold',False)
def lock(im,cx,cy,s,col=YEL,body=DK):
    d=ImageDraw.Draw(im);w=int(s);h=int(s*0.78);t=cy-h//2
    d.arc((cx-w*0.30,t-h*0.62,cx+w*0.30,t+h*0.30),180,360,fill=col,width=max(8,int(s*0.12)))
    d.rounded_rectangle((cx-w//2,t,cx+w//2,t+h),int(s*0.14),fill=col)
    d.ellipse((cx-s*0.09,t+h*0.30,cx+s*0.09,t+h*0.30+s*0.18),fill=body);d.rectangle((cx-s*0.035,t+h*0.45,cx+s*0.035,t+h*0.72),fill=body)
def phone(im,cx,y,w=420,h=760,locked=True):
    shadow(im,(cx-w//2,y,cx+w//2,y+h),70,18,22,150);d=ImageDraw.Draw(im)
    d.rounded_rectangle((cx-w//2,y,cx+w//2,y+h),70,fill=(30,30,38),outline=(216,178,91),width=8)
    d.rounded_rectangle((cx-w//2+22,y+22,cx+w//2-22,y+h-22),52,fill=(12,38,32))
    d.rounded_rectangle((cx-70,y+38,cx+70,y+62),12,fill=(30,30,38))
    lock(im,cx,y+h*0.40,w*0.30,GREEN if not locked else YEL,(12,38,32))
    t='Digite a senha' if locked else 'Desbloqueado';f=F(34,'SemiBold');d=ImageDraw.Draw(im);d.text((cx-d.textlength(t,font=f)/2,y+h*0.58),t,font=f,fill=WH)
    for i in range(4):d.ellipse((cx-90+i*60-12,y+h*0.70-12,cx-90+i*60+12,y+h*0.70+12),fill=(216,178,91) if (not locked or i<2) else None,outline=(216,178,91),width=4)
def tick(im,cx,cy,r=36,col=GREEN):
    d=ImageDraw.Draw(im);d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col);d.line((cx-r*0.45,cy,cx-r*0.1,cy+r*0.4,cx+r*0.5,cy-r*0.35),fill=DK,width=int(r*0.25),joint='curve')
def card_(im,x,y,w,h,r=44,fill=(255,255,255,240)):
    shadow(im,(x,y,x+w,y+h),r,10,14,120);d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),r,fill=fill)
def logo_(im,cx,y,s):
    L=Image.open(FO+'logo.png').convert('RGBA').resize((s,s),Image.LANCZOS);im.alpha_composite(L,(int(cx-s/2),int(y)))

# 1 — agora agende online
im=bg(1);lights(im,0,30)
logo_(im,W/2,210,380)
y=txt(im,'AGORA VOCÊ',W/2,640,100,WH)
y=txt(im,'AGENDA ONLINE!',W/2,y+0,118,YEL)
y=txt(im,'Escolha o dia e o horário do seu atendimento',W/2,y+14,42,WH,'SemiBold')
card_(im,140,y+50,800,300,56);d=ImageDraw.Draw(im)
for t_,sz,dy,col in (('Atendimento com hora marcada',40,38,(70,70,80)),('10h às 23h',100,95,(10,80,55)),('Espera Feliz - MG',36,205,(70,70,80))):
    f_=F(sz,'ExtraBold' if sz>60 else 'SemiBold');d.text((W/2-d.textlength(t_,font=f_)/2,y+50+dy-(10 if sz>60 else 0)),t_,font=f_,fill=col)
y=pill(im,W/2,y+400,'Agende pelo link da bio',56,(31,150,105))
arrow(im,W/2,y+16,y+95,GREEN)
sticker_slot(im,y+190,LINK,150,760)
foot(im);save(im,'story-1-agenda-online.jpg')

# 2 — celular bloqueado
im=bg(2);lights(im,0,30)
y=txt(im,'CELULAR',W/2,260,120,WH)
y=txt(im,'BLOQUEADO?',W/2,y+0,140,YEL)
y=txt(im,'A gente resolve.',W/2,y+10,82,GREEN)
phone(im,W/2,y+50,400,640,True)
y=y+50+640+50
y=pill(im,W/2,y,'Fale com a gente pelo link da bio',44,(31,150,105))
sticker_slot(im,y+120,LINK,120,700)
foot(im);save(im,'story-2-celular-bloqueado.jpg')

# 3 — serviços
im=bg(3);lights(im,0,30)
logo_(im,W/2,210,220)
y=txt(im,'NOSSOS SERVIÇOS',W/2,460,92,YEL)
y=txt(im,'iPhone e Android, com garantia',W/2,y+10,46,WH,'SemiBold')
itens=['Esqueci a senha do celular','Conta Google após formatar','Desbloqueio de operadora','Recuperação de ID Apple','Consulta de IMEI']
yy=y+50
for t_ in itens:
    card_(im,100,yy,880,128,64);d=ImageDraw.Draw(im);tick(im,180,yy+64,34)
    d.text((250,yy+64-F(46).getbbox('Ag')[3]/2-6),t_,font=F(46),fill=(20,40,34));yy+=158
y=pill(im,W/2,yy+25,'Agende pelo link da bio',50,(31,150,105))
sticker_slot(im,y+120,LINK,120,700)
foot(im);save(im,'story-3-servicos.jpg')

# 4 — IMEI
im=bg(4);lights(im,0,30)
y=txt(im,'VAI COMPRAR',W/2,270,100,WH)
y=txt(im,'UM CELULAR USADO?',W/2,y+0,92,YEL)
y=txt(im,'Consulte o IMEI antes. É grátis!',W/2,y+14,50,GREEN)
card_(im,110,y+50,860,420,60);d=ImageDraw.Draw(im)
d.text((W/2-d.textlength('Disque no celular',font=F(40,'SemiBold'))/2,y+95),'Disque no celular',font=F(40,'SemiBold'),fill=(70,70,80))
d.text((W/2-d.textlength('*#06#',font=F(190))/2,y+160),'*#06#',font=F(190),fill=(10,80,55))
d.text((W/2-d.textlength('e veja o número do aparelho',font=F(38,'SemiBold'))/2,y+395),'e veja o número do aparelho',font=F(38,'SemiBold'),fill=(70,70,80))
yy=y+520
for t_ in ['Verificador de IMEI no nosso site','Consulta de aparelho impedido']:
    tick(im,150,yy+34,30);d=ImageDraw.Draw(im);d.text((205,yy+4),t_,font=F(40,'SemiBold'),fill=WH);yy+=95
y=pill(im,W/2,yy+30,'Acesse pelo link da bio',50,(31,150,105))
sticker_slot(im,y+120,LINK,120,700)
foot(im);save(im,'story-4-consulte-imei.jpg')

# 5 — com responsabilidade
im=bg(5);lights(im,0,30)
y=txt(im,'DESBLOQUEIO COM',W/2,260,86,WH)
y=txt(im,'RESPONSABILIDADE',W/2,y+0,100,YEL)
itens=[('Somente para o dono','Nota fiscal, caixa ou comprovante no seu nome e documento com foto.'),('Aparelho com restrição, não','Não atendemos celular com bloqueio por roubo, furto ou perda.'),('Seus dados em sigilo','Não acessamos fotos, conversas ou contas.'),('Garantia no serviço','Testado na sua frente. Sem solução, sem cobrança.')]
yy=y+60
for t_,s_ in itens:
    card_(im,80,yy,920,210,50);d=ImageDraw.Draw(im);tick(im,160,yy+105,38)
    d.text((235,yy+34),t_,font=F(44),fill=(10,70,50));
    # descrição em duas linhas
    words=s_.split();ln='';lines=[]
    for w_ in words:
        if d.textlength(ln+' '+w_,font=F(30,'Medium'))>700 and ln:lines.append(ln);ln=w_
        else:ln=(ln+' '+w_).strip()
    lines.append(ln)
    for i,l in enumerate(lines):d.text((235,yy+98+i*40),l,font=F(30,'Medium'),fill=(70,70,80))
    yy+=240
y=pill(im,W/2,yy+20,'Agende pelo link da bio',48,(31,150,105))
foot(im);save(im,'story-5-responsabilidade.jpg')

# 6 — como funciona
im=bg(6);lights(im,0,30)
y=txt(im,'COMO FUNCIONA',W/2,270,112,YEL)
y=txt(im,'simples, rápido e seguro',W/2,y+8,54,WH,'SemiBold')
passos=[('1','Conte o seu caso','Pelo assistente do site ou pelo WhatsApp.'),('2','Diagnóstico','Passamos prazo e valor antes de começar.'),('3','Comprovação','Conferimos a documentação e o IMEI.'),('4','Aparelho liberado','Você testa na hora e sai com garantia.')]
yy=y+60
for n,t_,s_ in passos:
    card_(im,80,yy,920,190,50);d=ImageDraw.Draw(im);d.ellipse((110,yy+35,230,yy+155),fill=(31,185,127));f=F(84);bb=d.textbbox((0,0),n,font=f);d.text((170-(bb[2]-bb[0])/2-bb[0],yy+95-(bb[3]-bb[1])/2-bb[1]),n,font=f,fill=DK)
    d.text((260,yy+34),t_,font=F(46),fill=(10,70,50));d.text((260,yy+108),s_,font=F(32,'Medium'),fill=(70,70,80));yy+=220
y=pill(im,W/2,yy+25,'Agende pelo link da bio',50,(31,150,105))
sticker_slot(im,y+120,LINK,120,700)
foot(im);save(im,'story-6-como-funciona.jpg')
