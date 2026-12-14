# Imagens de divulgação do Açaí de Garrafa PVH (feed 1080x1350 e stories 1080x1920). Rodar: python3 gerar.py
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os
H=os.path.dirname(os.path.abspath(__file__))
FO=os.path.abspath(H+'/../pendente-publicar/acaigarrafapvh/alterados/.vercel/output/static/fotos/')+'/'
FD='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf';FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
PUR=(58,12,100);DEEP=(26,6,46);ORA=(245,160,45);CRE=(255,244,225);WH=(255,255,255)
def F(s,b=0):return ImageFont.truetype(FB if b else FD,s)
def bg(w,h):
    im=Image.new('RGB',(w,h));d=ImageDraw.Draw(im)
    for y in range(h):
        k=y/h;d.line((0,y,w,y),fill=(int(PUR[0]*(1-k)+DEEP[0]*k),int(PUR[1]*(1-k)+DEEP[1]*k),int(PUR[2]*(1-k)+DEEP[2]*k)))
    im=im.convert('RGBA');o=Image.new('RGBA',(w,h),(0,0,0,0));od=ImageDraw.Draw(o)
    od.ellipse((-260,-260,520,520),fill=(245,160,45,34));od.ellipse((w-420,h-520,w+360,h+260),fill=(150,60,220,46));od.ellipse((w-300,120,w+100,520),fill=(245,160,45,18))
    return Image.alpha_composite(im,o.filter(ImageFilter.GaussianBlur(30)))
def shadow(im,box,r,off=18,a=140,blur=26):
    s=Image.new('RGBA',im.size,(0,0,0,0));x0,y0,x1,y1=box;ImageDraw.Draw(s).rounded_rectangle((x0,y0+off,x1,y1+off),r,fill=(0,0,0,a));im.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)))
def photo(im,name,box,r=48,border=True):
    x0,y0,x1,y1=box;w,h=x1-x0,y1-y0;p=Image.open(FO+name).convert('RGB');s=max(w/p.width,h/p.height);p=p.resize((int(p.width*s)+1,int(p.height*s)+1),Image.LANCZOS)
    p=p.crop(((p.width-w)//2,(p.height-h)//2,(p.width-w)//2+w,(p.height-h)//2+h)).convert('RGBA')
    m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,fill=255);shadow(im,box,r)
    im.paste(p,(x0,y0),m)
    if border:ImageDraw.Draw(im).rounded_rectangle(box,r,outline=ORA,width=7)
def txt(im,t,xy,size,fill=WH,anchor='mm',b=0):ImageDraw.Draw(im).text(xy,t,font=F(size,b),fill=fill,anchor=anchor)
def fit(t,size,maxw,b=0):
    while F(size,b).getlength(t)>maxw and size>20:size-=2
    return size
def logo(im,cx,cy,r):
    l=Image.open(FO+'logo.png').convert('RGBA').resize((2*r,2*r),Image.LANCZOS);shadow(im,(cx-r,cy-r,cx+r,cy+r),r,10,120,16);im.alpha_composite(l,(cx-r,cy-r))
def pill(im,text,cx,y,size=54,fill=ORA,fg=DEEP,arrow=False,pad=60):
    f=F(size);tw=f.getlength(text)+(size*1.4 if arrow else 0);w=int(tw+pad*2);h=int(size*2.0);x0=cx-w//2;shadow(im,(x0,y,x0+w,y+h),h//2,10,120,14)
    d=ImageDraw.Draw(im);d.rounded_rectangle((x0,y,x0+w,y+h),h//2,fill=fill);tx=x0+pad+(size*1.4 if arrow else 0)
    if arrow:
        ax=x0+pad+size*0.5;ay=y+h//2;d.line((ax,ay+size*.45,ax,ay-size*.45),fill=fg,width=int(size*.16));d.line((ax-size*.32,ay-size*.1,ax,ay-size*.45),fill=fg,width=int(size*.16));d.line((ax+size*.32,ay-size*.1,ax,ay-size*.45),fill=fg,width=int(size*.16))
    d.text((tx,y+h//2),text,font=f,fill=fg,anchor='lm');return y+h
def price(im,label,val,cx,cy,w=300):
    h=150;x0=cx-w//2;shadow(im,(x0,cy-h//2,x0+w,cy+h//2),36,8,110,12);d=ImageDraw.Draw(im);d.rounded_rectangle((x0,cy-h//2,x0+w,cy+h//2),36,fill=CRE)
    d.text((cx,cy-34),label,font=F(40),fill=(90,20,140),anchor='mm');d.text((cx,cy+30),val,font=F(66),fill=(120,30,10),anchor='mm')
def foot(im,w,h,y):
    txt(im,'Delivery em Porto Velho · Zona Sul',(w//2,y),36,(235,220,250),b=1);txt(im,'@acaidegarrafapvh',(w//2,y+54),38,ORA,b=1)
os.makedirs(H+'/feed',exist_ok=True);os.makedirs(H+'/stories',exist_ok=True)
# ---------- FEED 1080x1350
def feed_link():
    W,Hh=1080,1350;im=bg(W,Hh);logo(im,W//2,150,92)
    txt(im,'AÇAÍ CREMOSO',(W//2,320),fit('AÇAÍ CREMOSO',108,960),WH);txt(im,'NA GARRAFA',(W//2,420),fit('NA GARRAFA',108,960),ORA)
    photo(im,'p_gar.jpg',(190,500,890,1010));pill(im,'ACESSE O LINK NA BIO',W//2,1060,56,arrow=True);foot(im,W,Hh,1240);return im
def feed_precos():
    W,Hh=1080,1350;im=bg(W,Hh);logo(im,W//2,130,80);txt(im,'AÇAÍ NA GARRAFA',(W//2,290),fit('AÇAÍ NA GARRAFA',96,960),WH);txt(im,'Morango com Ninho  ·  Nutella',(W//2,372),42,ORA,b=1)
    photo(im,'p_gar.jpg',(190,440,890,940))
    price(im,'300 ml','R$ 18',230,1040);price(im,'500 ml','R$ 25',540,1040);price(im,'1 litro','R$ 40',850,1040)
    pill(im,'PEÇA PELO LINK NA BIO',W//2,1150,50,arrow=True);foot(im,W,Hh,1300) if False else txt(im,'Delivery em Porto Velho · Zona Sul',(W//2,1305),34,(235,220,250),b=1);return im
def feed_doces():
    W,Hh=1080,1350;im=bg(W,Hh);txt(im,'DOCES ARTESANAIS',(W//2,120),fit('DOCES ARTESANAIS',100,960),WH);txt(im,'feitos com carinho para você',(W//2,205),42,ORA,b=1)
    items=[('p_bolo.jpg','Bolo no pote','R$ 12'),('p_mou.jpg','Mousse no pote','R$ 12'),('p_bom.jpg','Bombom no pote','R$ 10'),('p_mor.jpg','Morango do amor','R$ 10')]
    for i,(p,n,v) in enumerate(items):
        x=70+(i%2)*500;y=270+(i//2)*410;photo(im,p,(x,y,x+440,y+300),40);txt(im,n,(x+220,y+340),40,WH);txt(im,v,(x+220,y+388),40,ORA)
    pill(im,'ACESSE O LINK NA BIO',W//2,1110,54,arrow=True);txt(im,'Delivery em Porto Velho · Zona Sul',(W//2,1305),34,(235,220,250),b=1);return im
# ---------- STORIES 1080x1920
def story_link():
    W,Hh=1080,1920;im=bg(W,Hh);logo(im,W//2,300,120)
    txt(im,'PEÇA PELO',(W//2,560),fit('PEÇA PELO',130,960),WH);txt(im,'LINK DA BIO',(W//2,700),fit('LINK DA BIO',130,960),ORA)
    photo(im,'p_gar.jpg',(160,800,920,1500));pill(im,'TOQUE NO LINK DA BIO',W//2,1580,52,arrow=True);txt(im,'Açaí na garrafa e doces artesanais',(W//2,1790),40,(235,220,250),b=1);txt(im,'@acaidegarrafapvh',(W//2,1850),38,ORA,b=1);return im
def story_cardapio():
    W,Hh=1080,1920;im=bg(W,Hh);logo(im,W//2,230,100);txt(im,'AÇAÍ DE GARRAFA',(W//2,470),fit('AÇAÍ DE GARRAFA',116,960),WH);txt(im,'Morango com Ninho  ·  Nutella',(W//2,560),44,ORA,b=1)
    photo(im,'p_gar.jpg',(160,640,920,1260))
    for i,(l,v) in enumerate([('300 ml','R$ 18'),('500 ml','R$ 25'),('1 litro','R$ 40')]):price(im,l,v,230+i*310,1380)
    pill(im,'PEÇA PELO LINK NA BIO',W//2,1520,50,arrow=True);foot(im,W,Hh,1760);return im
def story_doces():
    W,Hh=1080,1920;im=bg(W,Hh);txt(im,'DOCES ARTESANAIS',(W//2,170),fit('DOCES ARTESANAIS',104,960),WH);txt(im,'Peça o seu pelo link da bio',(W//2,260),44,ORA,b=1)
    items=[('p_bolo.jpg','Bolo no pote','R$ 12'),('p_mou.jpg','Mousse no pote','R$ 12'),('p_bom.jpg','Bombom no pote','R$ 10'),('p_mor.jpg','Morango do amor','R$ 10')]
    for i,(p,n,v) in enumerate(items):
        x=70+(i%2)*500;y=340+(i//2)*520;photo(im,p,(x,y,x+440,y+380),40);txt(im,n,(x+220,y+425),42,WH);txt(im,v,(x+220,y+480),42,ORA)
    pill(im,'TOQUE NO LINK DA BIO',W//2,1450,52,arrow=True);foot(im,W,Hh,1700);return im
for n,f in [('feed/01-link-na-bio',feed_link),('feed/02-precos-garrafa',feed_precos),('feed/03-doces-artesanais',feed_doces),('stories/01-link-da-bio',story_link),('stories/02-cardapio-garrafa',story_cardapio),('stories/03-doces',story_doces)]:
    f().convert('RGB').save(H+'/'+n+'.jpg',quality=92,optimize=True);print(n)
