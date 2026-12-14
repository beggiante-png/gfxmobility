# Imagens de divulgação da Galacha Barbershop (agenda online). Rodar: python3 gerar.py
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os
H=os.path.dirname(os.path.abspath(__file__))
WET=H+'/_fontes/wet.ttf';BEB=H+'/_fontes/bebas.ttf';INT='/usr/share/fonts/opentype/inter/Inter-Bold.otf';INTB='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
BG=(11,11,12);GOLD=(240,199,94);WH=(244,244,245);MUT=(165,165,173);CARD=(24,24,27);LINE=(48,48,53)
URL='galachabarbershop.vercel.app'
def F(p,s):return ImageFont.truetype(p,s)
def bg(w,h):
    im=Image.new('RGB',(w,h),BG).convert('RGBA');o=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(o)
    for i in range(-4,10):d.polygon([(i*240,0),(i*240+70,0),(i*240+70+h,h),(i*240+h,h)],fill=(255,255,255,9))
    d.ellipse((w-520,-300,w+300,520),fill=(240,199,94,26));im=Image.alpha_composite(im,o.filter(ImageFilter.GaussianBlur(40)));
    o2=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(o2)
    for i in range(-4,10):d.polygon([(i*240,0),(i*240+70,0),(i*240+70+h,h),(i*240+h,h)],fill=(255,255,255,8))
    return Image.alpha_composite(im,o2)
def shadow(im,box,r,off=14,a=150,bl=22):
    s=Image.new('RGBA',im.size,(0,0,0,0));x0,y0,x1,y1=box;ImageDraw.Draw(s).rounded_rectangle((x0,y0+off,x1,y1+off),r,fill=(0,0,0,a));im.alpha_composite(s.filter(ImageFilter.GaussianBlur(bl)))
def T(im,t,xy,font,fill=WH,anchor='mm'):ImageDraw.Draw(im).text(xy,t,font=font,fill=fill,anchor=anchor)
def fit(p,t,size,maxw):
    while ImageFont.truetype(p,size).getlength(t)>maxw and size>20:size-=2
    return F(p,size)
def mark(im,cx,y,size=70):
    f=F(WET,size);d=ImageDraw.Draw(im);d.text((cx,y),'Galacha',font=f,fill=WH,anchor='mm');d.text((cx,y+size*1.0),'Barbershop',font=f,fill=GOLD,anchor='mm')
def pill(im,text,cx,y,size=44,arrow=False):
    f=F(INTB,size);tw=f.getlength(text)+(size*1.2 if arrow else 0);w=int(tw+size*1.6);h=int(size*2.1);x0=cx-w//2;shadow(im,(x0,y,x0+w,y+h),h//2,10,130,14)
    d=ImageDraw.Draw(im);d.rounded_rectangle((x0,y,x0+w,y+h),h//2,fill=WH);tx=x0+size*0.8
    d.text((tx,y+h//2),text,font=f,fill=(10,10,12),anchor='lm')
    if arrow:
        ax=x0+w-size*1.25;ay=y+h//2;wd=int(size*.13);d.line((ax,ay+size*.4,ax,ay-size*.4),fill=(10,10,12),width=wd);d.line((ax-size*.3,ay-size*.08,ax,ay-size*.4),fill=(10,10,12),width=wd);d.line((ax+size*.3,ay-size*.08,ax,ay-size*.4),fill=(10,10,12),width=wd)
    return y+h
def foot(im,w,y):T(im,URL,(w//2,y),F(INT,32),MUT)
def pole(im,x,y0,y1,wd=50):
    d=ImageDraw.Draw(im);d.rounded_rectangle((x,y0,x+wd,y1),wd//2,fill=(240,240,240))
    for k in range(-6,40):
        yy=y0+k*60;d.polygon([(x,yy),(x+wd,yy+wd*0.9),(x+wd,yy+wd*0.9+26),(x,yy+26)],fill=GOLD)
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).rounded_rectangle((x,y0,x+wd,y1),wd//2,fill=255);return m
def phone(im,x,y,w,h,rows,title):
    shadow(im,(x,y,x+w,y+h),54,24,170,30);d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),54,fill=(8,8,9),outline=(70,70,78),width=6)
    ix,iy=x+22,y+26;iw=w-44;d.rounded_rectangle((ix,iy,ix+iw,y+h-26),36,fill=(15,15,17))
    d.text((ix+iw//2,iy+44),title,font=F(BEB,40),fill=GOLD,anchor='mm');yy=iy+96
    for n,p,sel in rows:
        d.rounded_rectangle((ix+18,yy,ix+iw-18,yy+96),22,fill=CARD,outline=GOLD if sel else LINE,width=3 if sel else 2)
        d.ellipse((ix+38,yy+30,ix+74,yy+66),outline=GOLD if sel else MUT,width=4,fill=GOLD if sel else None)
        d.text((ix+96,yy+48),n,font=F(INT,30),fill=WH,anchor='lm');d.text((ix+iw-38,yy+48),p,font=F(INTB,30),fill=GOLD,anchor='rm');yy+=112
def post1():
    W,Hh=1080,1350;im=bg(W,Hh);mark(im,W//2,130,76);
    # calendário
    cx,cy,cw,ch=170,330,740,520;shadow(im,(cx,cy,cx+cw,cy+ch),40,22,160,28);d=ImageDraw.Draw(im);d.rounded_rectangle((cx,cy,cx+cw,cy+ch),40,fill=CARD,outline=LINE,width=3)
    d.text((cx+40,cy+56),'AGENDA',font=F(BEB,56),fill=WH,anchor='lm');d.rounded_rectangle((cx+cw-230,cy+26,cx+cw-36,cy+86),30,fill=GOLD);d.text((cx+cw-133,cy+56),'ONLINE',font=F(INTB,28),fill=(20,15,5),anchor='mm')
    for i,l in enumerate('DSTQQSS'):d.text((cx+80+i*93,cy+130),l,font=F(INT,26),fill=MUT,anchor='mm')
    n=1
    for r in range(4):
        for c in range(7):
            x=cx+80+c*93;y=cy+205+r*82;sel=(n==17)
            if sel:d.ellipse((x-34,y-34,x+34,y+34),fill=GOLD)
            d.text((x,y),str(n),font=F(INTB,30),fill=(20,15,5) if sel else WH,anchor='mm');n+=1
    t=Image.new('RGBA',(W,Hh),(0,0,0,0))
    T(im,'AGORA TEMOS',(W//2,960),fit(BEB,'AGORA TEMOS',150,940),WH);T(im,'AGENDA ONLINE',(W//2,1090),fit(BEB,'AGENDA ONLINE',160,940),GOLD)
    pill(im,'AGENDE PELO LINK NA BIO',W//2,1170,40,True);foot(im,W,1310);return im
def post2():
    W,Hh=1080,1350;im=bg(W,Hh);T(im,'SEU HORÁRIO',(W//2,120),F(BEB,120),WH);T(im,'NA PALMA DA MÃO',(W//2,235),F(BEB,120),GOLD)
    phone(im,290,340,500,820,[('Corte degradê','R$ 50',1),('Corte + Barba','R$ 80',0),('Barba','R$ 40',0),('Sobrancelha','R$ 15',0),('Pigmentação','R$ 80',0)],'ESCOLHA O SERVIÇO')
    pill(im,'AGENDE PELO LINK NA BIO',W//2,1200,40,True);foot(im,W,1325);return im
def post3():
    W,Hh=1080,1350;im=bg(W,Hh);mk=pole(im,930,0,Hh,64);
    lay=Image.new('RGBA',im.size,(0,0,0,0));pm=Image.new('RGBA',im.size,(0,0,0,0));dd=ImageDraw.Draw(pm)
    dd.rounded_rectangle((930,0,994,Hh),32,fill=(240,240,240))
    for k in range(-6,40):
        yy=k*70;dd.polygon([(930,yy),(994,yy+58),(994,yy+58+32),(930,yy+32)],fill=GOLD)
    im.paste(pm,(0,0),mk)
    f=F(BEB,170);y=150
    for t,c in [('SEM FILA.',WH),('SEM ESPERA.',WH),('SEM',GOLD),('COMPLICAÇÃO.',GOLD)]:
        d=ImageDraw.Draw(im);d.text((70,y),t,font=fit(BEB,t,170,800),fill=c,anchor='lm');y+=165
    d=ImageDraw.Draw(im);y=860
    for t in ['Agende a qualquer hora e lugar','Veja os horários livres na hora','Salve na agenda do seu celular']:
        d.ellipse((74,y-22,118,y+22),fill=GOLD);d.line((86,y,95,y+9),fill=(20,15,5),width=6);d.line((95,y+9,108,y-9),fill=(20,15,5),width=6);d.text((140,y),t,font=F(INT,38),fill=WH,anchor='lm');y+=82
    pill(im,'AGENDE PELO LINK NA BIO',480,1130,38,True);d.text((480,1280),URL,font=F(INT,32),fill=MUT,anchor='mm');return im
def post4():
    W,Hh=1080,1350;im=bg(W,Hh);mark(im,W//2,120,70);T(im,'CARTÃO',(W//2,330),F(BEB,150),WH);T(im,'FIDELIDADE',(W//2,460),F(BEB,170),GOLD)
    T(im,'A cada 8 atendimentos,',(W//2,580),F(INT,40),WH);T(im,'o próximo corte é por nossa conta.',(W//2,634),F(INT,40),WH)
    d=ImageDraw.Draw(im)
    for i in range(8):
        r,c=divmod(i,4);x=190+c*233;y=740+r*200
        if i<7:d.ellipse((x-80,y-80,x+80,y+80),outline=(110,110,118),width=4);d.text((x,y),'✂',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',70),fill=(150,150,158),anchor='mm')
        else:
            d.ellipse((x-84,y-84,x+84,y+84),fill=GOLD);d.text((x,y-14),'CORTE',font=F(BEB,50),fill=(20,15,5),anchor='mm');d.text((x,y+32),'GRÁTIS',font=F(BEB,56),fill=(20,15,5),anchor='mm')
    T(im,'Agende pelo link, seja atendido e junte seus selos.',(W//2,1120),F(INT,34),MUT);pill(im,'AGENDE PELO LINK NA BIO',W//2,1170,40,True);foot(im,W,1310);return im
def post5():
    W,Hh=1080,1350;im=bg(W,Hh);mark(im,W//2,120,66);T(im,'TABELA DE',(W//2,310),F(BEB,100),WH);T(im,'SERVIÇOS',(W//2,410),F(BEB,150),GOLD)
    L=[('Corte degradê','R$ 50'),('Corte degradê navalhado','R$ 55'),('Barba','R$ 40'),('Corte + Barba','R$ 80'),('Sobrancelha','R$ 15'),('Pezinho','R$ 25'),('Pigmentação','R$ 80'),('Luzes','R$ 120'),('Reflexo','R$ 140'),('Platinado','R$ 150')]
    d=ImageDraw.Draw(im);y=510
    for n,p in L:
        d.rounded_rectangle((120,y,960,y+66),20,fill=CARD,outline=LINE,width=2);d.text((150,y+33),n,font=F(INT,32),fill=WH,anchor='lm');d.text((930,y+33),p,font=F(INTB,34),fill=GOLD,anchor='rm');y+=76
    pill(im,'AGENDE PELO LINK NA BIO',W//2,1290-0,0) if False else None
    T(im,'Agende pelo link da bio',(W//2,1300),F(INTB,38),WH);return im
def story1():
    W,Hh=1080,1920;im=bg(W,Hh);mark(im,W//2,190,74);T(im,'AGENDA ONLINE',(W//2,390),F(INT,34),GOLD);T(im,'COMO AGENDAR',(W//2,520),fit(BEB,'COMO AGENDAR',190,960),WH);T(im,'SEU HORÁRIO',(W//2,680),fit(BEB,'SEU HORÁRIO',190,960),GOLD)
    d=ImageDraw.Draw(im);S=[('1','Escolha o serviço','Corte, barba, sobrancelha e mais. Pode marcar mais de um.'),('2','Escolha o barbeiro, o dia e o horário','Veja na hora os horários livres.'),('3','Confirme e pronto!','Salve na agenda do celular e avise a barbearia no WhatsApp.')]
    y=800
    for n,t,s in S:
        d.rounded_rectangle((70,y,1010,y+230),30,fill=CARD,outline=LINE,width=3);d.text((150,y+115),n,font=F(BEB,170),fill=GOLD,anchor='mm');d.text((250,y+78),t,font=fit(INTB,t,40,720),fill=WH,anchor='lm')
        # quebra simples
        words=s.split();ln='';yy=y+138
        for w in words:
            if F(INT,32).getlength(ln+' '+w)>720:d.text((250,yy),ln.strip(),font=F(INT,32),fill=MUT,anchor='lm');yy+=42;ln=w
            else:ln+=' '+w
        d.text((250,yy),ln.strip(),font=F(INT,32),fill=MUT,anchor='lm');y+=260
    pill(im,'LINK NA BIO',W//2,1620,48,True);T(im,URL,(W//2,1810),F(INT,34),MUT);return im
def story2():
    W,Hh=1080,1920;im=bg(W,Hh);mark(im,W//2,330,130);T(im,'AGENDA ONLINE',(W//2,640),F(INT,36),GOLD)
    T(im,'AGENDE',(W//2,840),fit(BEB,'AGENDE',360,960),WH);T(im,'AGORA',(W//2,1130),fit(BEB,'AGORA',380,960),GOLD)
    T(im,'Seu horário na Galacha Barbershop',(W//2,1380),F(INT,40),WH);T(im,'a um toque de distância.',(W//2,1436),F(INT,40),WH)
    pill(im,'LINK NA BIO',W//2,1530,56,True);T(im,'Segunda a sábado · 9h às 19h',(W//2,1760),F(INT,36),MUT);T(im,URL,(W//2,1830),F(INT,34),MUT);return im
os.makedirs(H+'/feed',exist_ok=True);os.makedirs(H+'/stories',exist_ok=True)
for n,f in [('feed/01-agora-temos-agenda-online',post1),('feed/02-seu-horario-na-palma-da-mao',post2),('feed/03-sem-fila-sem-espera',post3),('feed/04-cartao-fidelidade',post4),('feed/05-tabela-de-servicos',post5),('stories/01-como-agendar',story1),('stories/02-agende-agora',story2)]:
    f().convert('RGB').save(H+'/'+n+'.jpg',quality=92,optimize=True);print(n)
