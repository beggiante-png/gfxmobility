from PIL import Image,ImageDraw,ImageFont
import sys,os
F=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/s/655338921603/scratchpad/ldc/f/'
BR=(74,42,28);PK=(201,123,132);CR=(251,243,238);WH=(255,255,255)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(s):return ImageFont.truetype(FB,s)
def cov(im,w,h):
    r=max(w/im.width,h/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS);x=(im.width-w)//2;y=(im.height-h)//2;return im.crop((x,y,x+w,y+h))
def ctext(d,y,t,f,fill,W=1080):
    w=d.textlength(t,font=f);d.text(((W-w)/2,y),t,font=f,fill=fill)
def wrap(d,t,f,mw):
    L=[];c=''
    for w in t.split():
        if d.textlength((c+' '+w).strip(),font=f)<=mw:c=(c+' '+w).strip()
        else:L.append(c);c=w
    return L+[c]
logo=Image.open(F+'logo.jpg').convert('RGB')
def lg(s):
    m=Image.new('L',(s,s),0);ImageDraw.Draw(m).ellipse((0,0,s-1,s-1),fill=255);o=logo.resize((s,s),Image.LANCZOS);r=Image.new('RGB',(s,s),CR);r.paste(o,(0,0),m);return r,m
def post(name,photos,titulo,sub,preco,cta='Peça pelo link do cardápio',W=1080,H=1350):
    c=Image.new('RGB',(W,H),BR);ph=860
    if len(photos)==1:c.paste(cov(Image.open(F+photos[0]+'.jpg').convert('RGB'),W,ph),(0,0))
    else:
        n=len(photos);w=W//n
        for i,p in enumerate(photos):c.paste(cov(Image.open(F+p+'.jpg').convert('RGB'),w-(6 if i<n-1 else 0),ph),(i*w,0))
    d=ImageDraw.Draw(c)
    d.rectangle((0,ph,W,ph+10),fill=PK)
    l,m=lg(150);c.paste(l,(W-190,30),m)
    y=ph+40
    f=ft(66)
    for ln in wrap(d,titulo,f,W-120):ctext(d,y,ln,f,WH);y+=80
    f2=ft(36)
    for ln in wrap(d,sub,f2,W-160):ctext(d,y+6,ln,f2,(240,214,205));y+=46
    if preco:
        f3=ft(54);t=preco;w=d.textlength(t,font=f3)+80;d.rounded_rectangle(((W-w)/2,H-170,(W+w)/2,H-100),35,fill=PK);ctext(d,H-163,t,f3,WH)
    ctext(d,H-70,cta+' · @la_doceriarc',ft(30),(240,214,205))
    c.save(name,quality=90)
post('01-cardapio-digital.jpg',['copo2','casc2','brow5'],'Nosso cardápio digital chegou!','Escolha, monte seu pedido e envie direto no WhatsApp.',None,'Link na bio')
post('02-acai.jpg',['acai_confete'],'Açaí cremoso do seu jeito','300 ml (3 acomp.) · 400 ml (4) · 500 ml (5). Adicionais e frutas à parte.','A partir de R$ 15')
post('03-copo-da-felicidade.jpg',['copo2'],'Copo da Felicidade','10 sabores em camadas cremosas. 200 ml R$ 15 · 300 ml R$ 20.','R$ 15 | R$ 20')
post('04-fatia-pizza-brownie.jpg',['brow5'],'Fatia Pizza de Brownie','7 sabores: Ninho, brigadeiro, morango, Nutella e mais.','R$ 15 cada')
post('05-cones-trufados.jpg',['cone2'],'Cones Trufados','Brigadeiro, Oreo, Ninho, Ferrero Rocher e mais sabores.','R$ 10 cada')
post('06-cascone-gourmet.jpg',['casc2'],'Cascone Gourmet','9 sabores, de Kinder Bueno a surpresa de uva.','R$ 15 cada')
post('07-pao-de-mel.jpg',['pao_pacote'],'Pão de Mel','Doce de leite, prestígio, brigadeiro ou maracujá.','R$ 10 cada')
post('08-hora-marcada-encomendas.jpg',['pao_fatia','copo1','brow3'],'Somente com hora marcada','Entregamos em Rio Claro. Aceitamos encomendas! WhatsApp (19) 97100-4205.',None,'Agende pelo link')
# story com link
W,H=1080,1920;c=Image.new('RGB',(W,H),BR);d=ImageDraw.Draw(c)
for i,(p,y) in enumerate([('copo2',0),('casc2',0)]):c.paste(cov(Image.open(F+p+'.jpg').convert('RGB'),W//2-4,820),(i*(W//2+4),160))
c.paste(cov(Image.open(F+'brow5.jpg').convert('RGB'),W,520),(0,990))
l,m=lg(220);c.paste(l,((W-220)//2,-10+0),m) if False else None
ctext(d,40,'La Doceria',ft(80),WH)
d.rounded_rectangle((90,1560,W-90,1760),50,fill=PK);ctext(d,1590,'PEÇA PELO SITE',ft(72),WH);ctext(d,1685,'Cardápio digital · toque no link',ft(40),WH)
ctext(d,1810,'Somente com hora marcada · Rio Claro',ft(36),(240,214,205))
c.save('09-story-link.jpg',quality=90)
