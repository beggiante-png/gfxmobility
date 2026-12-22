# Gera o pacote do site "Jujuka Doces e Refrescos" (Itaquaquecetuba-SP) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo jjk_), função de push (jjk-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'jujuka/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Jujuka Doces e Refrescos';WA='5511927309864';IG=None;PFX='jjk'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'jujuka-'+k))
# ---------- limpa e copia a base (sem o gerador e sem SQL específico do outro site)
if os.path.exists(DST+'alterados'):shutil.rmtree(DST+'alterados')
shutil.copytree(SRC+'alterados',DST+'alterados')
if os.path.exists(DST+'push'):shutil.rmtree(DST+'push')
os.makedirs(DST+'push')
for f in os.listdir(OUT+'fotos'):os.remove(OUT+'fotos/'+f)
BG=(24,10,40)
def save(n,im,q=88):im.convert('RGB').save(OUT+'fotos/'+n,quality=q,optimize=True)
# ---------- logo (foto de perfil redonda) e ícones
L0=Image.open(H+'/fontes/logo.jpg').convert('RGB')
W0=1284;pc=L0.getpixel((14,14));cv=Image.new('RGBA',(W0,W0),(0,0,0,0));ImageDraw.Draw(cv).ellipse((0,0,W0-1,W0-1),fill=(255,160,205,255))
_s=int(W0*0.80);_lo=L0.resize((_s,int(_s*L0.height/L0.width)),Image.LANCZOS).convert('RGBA');cv.alpha_composite(_lo,((W0-_lo.width)//2,(W0-_lo.height)//2))
m=Image.new('L',(W0,W0),0);ImageDraw.Draw(m).ellipse((0,0,W0-1,W0-1),fill=255);cv.putalpha(m);lg=cv
lg.resize((512,512),Image.LANCZOS).save(OUT+'fotos/logo.png')
def icon(s,pad):
    c=Image.new('RGB',(s,s),(59,15,107));t=s-2*pad;x=lg.resize((t,t),Image.LANCZOS);c.paste(x,(pad,pad),x);return c
icon(192,8).save(OUT+'icone-192.png');icon(512,20).save(OUT+'icone-512.png');icon(512,80).save(OUT+'icone-maskable-512.png')
_l=Image.new('RGB',(700,700),BG);_x=lg.resize((620,620),Image.LANCZOS);_l.paste(_x,(40,40),_x)
_h=Image.new('RGB',(1000,1000),BG);_y=lg.resize((900,900),Image.LANCZOS);_h.paste(_y,(50,50),_y);save('hero.jpg',_h,86);save('sobre.jpg',_l.resize((1000,1000)),84);save('p_logo.jpg',_l,86)
# banner do topo (degradê roxo com o logo)
B=Image.new('RGB',(1600,900));d=ImageDraw.Draw(B)
for y in range(900):k=y/900;d.line((0,y,1600,y),fill=(int(92-50*k),int(18-6*k),int(150-70*k)))
ov=Image.new('RGBA',(1600,900),(0,0,0,0));o=ImageDraw.Draw(ov)
for i in range(-3,9):o.polygon([(i*260,0),(i*260+90,0),(i*260+990,900),(i*260+900,900)],fill=(255,255,255,12))
B=Image.alpha_composite(B.convert('RGBA'),ov);big=lg.resize((780,780),Image.LANCZOS);sh=Image.new('RGBA',(900,900),(0,0,0,0));ImageDraw.Draw(sh).ellipse((60,90,840,870),fill=(0,0,0,120));B.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)),(350,0));B.alpha_composite(big,(410,60));B.convert('RGB').save(OUT+'fotos/banner.jpg',quality=86,optimize=True)
Image.open(H+'/fontes/topo.jpg').convert('RGB').resize((1800,856),Image.LANCZOS).save(OUT+'fotos/topo.jpg',quality=86,optimize=True)
# ---------- cardápio
# (chave, nome, preço, categoria, descrição, foto (arquivo, recorte))
A5='Açaí de garrafa 500 ml';A3='Açaí de garrafa 300 ml';DC='Doces';BG='Bebidas gourmet'
PROD=[('tradicional500','Açaí de garrafa Tradicional · 500 ml',20,A5,'Açaí na garrafa de 500 ml, gelado e cremoso, no sabor tradicional.','tradicional500'),
('ninho-nutella500','Açaí de garrafa Ninho com Nutella · 500 ml',26,A5,'Açaí na garrafa de 500 ml com creme de leite Ninho e Nutella.','ninho_nutella500'),
('nutella500','Açaí de garrafa Nutella · 500 ml',26,A5,'Açaí na garrafa de 500 ml com Nutella.','nutella500'),
('mousse-maracuja300','Açaí de garrafa Mousse de Maracujá · 300 ml',15,A3,'Açaí na garrafa de 300 ml com mousse de maracujá.','mousse_maracuja300'),
('mousse-morango300','Açaí de garrafa Mousse de Morango · 300 ml',15,A3,'Açaí na garrafa de 300 ml com mousse de morango.','mousse_morango300'),
('pacoca300','Açaí de garrafa Paçoca · 300 ml',15,A3,'Açaí na garrafa de 300 ml com paçoca.','pacoca300'),
('mousse-limao','Mousse de limão',8,DC,'Mousse de limão cremosa e geladinha, com raspas de limão.','mousse_limao'),
('mousse-morango','Mousse de morango',8,DC,'Mousse de morango cremosa, com calda de morango.','mousse_morango_doce'),
('surpresa-morango','Surpresa de morango',20,DC,'Surpresa de morango: sobremesa no pote com morango e granulado.','surpresa_morango'),
('bebida-morango-choc','Bebida gourmet de morango com chocolate',18,BG,'Batidinha de morango com chocolate.','bebida_morango_choc')]
# fotos novas enviadas pelo dono (altas, 4:5): a garrafa inteira cabe no quadrado; os lados são completados com a faixa
# do fundo da própria foto, espelhada e nítida. (topo, base, esquerda, direita) da garrafa, em pixels da foto.
BOX={'pacoca300':(100,1645,455,945),'nutella500':(95,1640,485,1050),'tradicional500':(55,1705,432,972),'ninho-nutella500':(118,1640,435,975),'mousse-morango300':(38,1715,460,965),'bebida-morango-choc':(95,1700,465,945),'mousse-maracuja300':(45,1715,435,980)}
CROPSQ={'surpresa-morango':352,'mousse-limao':271,'mousse-morango':271}  # potinho: só recorta um quadrado (início y)
def _pp(k,n):
    i=k%(2*n);return i if i<n else 2*n-1-i
def foto(chave,f):
    if chave in CROPSQ:
        im=Image.open(H+'/fontes/%s.jpg'%f).convert('RGB');y0=CROPSQ[chave];out=im.crop((0,y0,im.width,y0+im.width)).resize((800,800),Image.LANCZOS)
        n='p_%s-2.jpg'%chave;save(n,out,90);return 'fotos/'+n
    if chave in BOX:
        import numpy as np
        im=Image.open(H+'/fontes/%s.jpg'%f).convert('RGB');W_,H_=im.size;t,b,l,r=BOX[chave];S=min(int((b-t)/0.95),H_);cy=(t+b)//2
        y0=max(0,min(H_-S,cy-S//2));a=np.array(im.crop((0,y0,W_,y0+S)));pad=max(0,(S-W_)//2);pr=max(0,S-W_-pad);l-=25;r+=25
        Lp=np.stack([a[:,_pp(k,l)] for k in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-_pp(k,W_-r)] for k in range(pr)],1)
        out=Image.fromarray(np.concatenate([Lp,a,Rp],1)).resize((800,800),Image.LANCZOS)
        n='p_%s-2.jpg'%chave;save(n,out,90);return 'fotos/'+n
    im=Image.open(H+'/fontes/%s.jpg'%f).convert('RGB');s_=min(im.size);t=im.crop(((im.width-s_)//2,(im.height-s_)//2,(im.width+s_)//2,(im.height+s_)//2)).resize((700,700),Image.LANCZOS)
    t=t.filter(ImageFilter.UnsharpMask(radius=1.5,percent=60,threshold=2));n='p_%s.jpg'%chave;save(n,t,90);return 'fotos/'+n
P=[]
for k,n,pr,c,d,ref in PROD:
    P.append(dict(id=uid(k),n=n,p=float(pr),c=c,img=foto(k,ref),d=d,o=[]))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='doces e refrescos com muito carinho e sabor: açaí de garrafa, mousses, doces e bebidas gourmet. Delivery em Itaquaquecetuba - SP. Peça pelo site.'
HORA1='Seg a sáb 14h–19h · Dom 13h–18h'
ENDER='Av. Fernando Vasconcelos Rossi, 2220 · Vila Miranda, Itaquaquecetuba - SP'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA1),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA1),
      ('Nosso sabor adoçando sua vida.','Sabor e refrescância em cada detalhe.'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Doces irresistíveis, refrescos deliciosos e muito carinho em cada detalhe. Açaí de garrafa, mousses, doces e bebidas gourmet. Peça pelo site e receba rápido.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Muito carinho e sabor em cada detalhe</h2>'),
      ('<span>Loja delivery</span>','<span>'+ENDER+'</span>'),('Loja delivery',ENDER),
      ('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo.jpg'),
      ('1 garrafa de 500 ml grátis','1 açaí de garrafa de 300 ml grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<a class="mvp-cta[^"]*" href="https://www\.instagram\.com/acai_na_garrafa088/"[^>]*>.*?</a>','',s,flags=re.S)
    s=s.replace('acai_na_garrafa088','')
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>Está com vontade de adoçar o seu dia e se refrescar com muito sabor? Na Jujuka você encontra doces irresistíveis, refrescos deliciosos e muito carinho e sabor em cada detalhe. Experimente, apaixone-se e descubra o prazer de saborear cada momento! Peça pelo site.</p>',s)
    s=s.replace('Açaí na Garrafa',NOME)
    return s
def prefixo(s):return re.sub(r'(?<![A-Za-z])gar(?![A-Za-z])',PFX,s)
# ---------- index.html
s=open(SS+'index.html',encoding='utf8').read()
a=s.index('<div class="bt-grid">')+len('<div class="bt-grid">');b=s.index('</div><p class="empty"',a)
arts=re.findall(r'<article class="bt-card rv".*?</article>',s[a:b],re.S);assert ''.join(arts)==s[a:b]
mod=arts[0];p0=json.loads(re.search(r'id="mvp-menu">(.*?)</script>',s,re.S).group(1))['products']
antigo=[v for v in p0.values() if v['n'].startswith('Açaí natural')][0]
def card(i,p):
    c=mod
    for x,y in [(antigo['n'],p['n']),(antigo['d'],p['d']),('R$ 20,00',brl(p['p'])),('"20.0"','"%s"'%p['p']),('cat-tradicionais',slug(p['c'])),('fotos/p_gar.jpg',p['img'])]:c=c.replace(x,y)
    c=re.sub(r'data-add="[^"]+"','data-add="%s"'%p['id'],c);c=re.sub(r'--dl:[\d.]+s','--dl:%.2fs'%((i%6)*0.06),c,count=1);return c
s=s[:a]+''.join(card(i,p) for i,p in enumerate(P))+s[b:]
chips='<button type="button" data-filter="all" aria-pressed="true">Todos</button>'+''.join(f'<button type="button" data-filter="{slug(c)}" aria-pressed="false">{c}</button>' for c in cats)
s=re.sub(r'<div class="chips bt-chips".*?</div>(?=<div class="bt-grid">)','<div class="chips bt-chips" role="group" aria-label="Categorias">'+chips+'</div>',s,count=1,flags=re.S)
mm=re.search(r'(id="mvp-menu">)(.*?)(</script>)',s,re.S);menu=json.loads(mm.group(2));menu['products']={p['id']:{'n':p['n'],'p':p['p'],'d':p['d'],'c':p['c'],'i':p['img'],'o':[]} for p in P}
s=s[:mm.start(2)]+json.dumps(menu,ensure_ascii=False)+s[mm.end(2):]
s=prefixo(textos(s));s=s.replace('jjk-v28','jjk-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2288/1088!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2288/1088!important}}</style>',1)
open(OUT+'index.html','w',encoding='utf8').write(s)
# ---------- painel.html
p=open(SS+'painel.html',encoding='utf8').read()
def jget(t,marker):
    j=t.index(marker)+(len(marker) if marker.endswith('>') else len(marker)-1);o,e=json.JSONDecoder().raw_decode(t[j:]);return j,e,o
def jrep(t,marker,obj):
    j,e,_=jget(t,marker);return t[:j]+json.dumps(obj,ensure_ascii=False)+t[j+e:]
j,e,store=jget(p,'id="mvp-store">');store['name']=NOME;store['wa']=WA;store['products']=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":True} for x in P]
p=p[:j]+json.dumps(store,ensure_ascii=False)+p[j+e:]
p=jrep(p,'DEF={',{x['id']:x['o'] for x in P});p=jrep(p,'NAMES={',{x['id']:x['n'] for x in P});p=jrep(p,'OPT={',{x['id']:{"n":"","o":[]} for x in P})
p=prefixo(textos(p));p=p.replace('Painel Brisa Gelada','Painel Brisa Gelada')
open(OUT+'painel.html','w',encoding='utf8').write(p)
for f in ('adm/index.html','admin/index.html','sw.js','painel-sw.js','manifest.webmanifest','painel.webmanifest'):
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('jjk-v29','jjk-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-jjk-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":True} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Jujuka: cardápio inicial (6 açaís de garrafa, 3 doces e 1 bebida gourmet). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.jjk_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'jujuka','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
