# Gera o pacote do site Açaí & Prazer (modelo: pacote do Açaí do Tubarão atual). Rodar: python3 gerar_site.py
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaidotubarao/alterados/.vercel/output/static/'
OUT=R+'acaieprazer/alterados/.vercel/output/static/'
if os.path.exists(R+'acaieprazer/alterados'):shutil.rmtree(R+'acaieprazer/alterados')
os.makedirs(OUT+'fotos');os.makedirs(OUT+'adm');os.makedirs(OUT+'admin')
shutil.copy(SRC+'../config.json',OUT+'../config.json')
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'prazer-'+k))
C=Image.open(H+'/fontes/cardapio.jpg').convert('RGB');T=Image.open(H+'/fontes/trufado.jpg').convert('RGB');M=Image.open(H+'/fontes/morango.jpg').convert('RGB');L0=Image.open(H+'/fontes/logo_origem.jpg').convert('RGB')
BG=(24,10,40)
def save(n,im,q=86):im.convert('RGB').save(OUT+'fotos/'+n,quality=q,optimize=True)
lg=L0.crop((218,30,1066,878)).convert('RGBA');m=Image.new('L',lg.size,0);ImageDraw.Draw(m).ellipse((0,0,lg.width-1,lg.height-1),fill=255);lg.putalpha(m)
lg.resize((512,512),Image.LANCZOS).save(OUT+'fotos/logo.png')
def icon(s,pad):
    c=Image.new('RGB',(s,s),(59,15,107));t=s-2*pad;x=lg.resize((t,t),Image.LANCZOS);c.paste(x,(pad,pad),x);return c
icon(192,8).save(OUT+'icone-192.png');icon(512,20).save(OUT+'icone-512.png');icon(512,80).save(OUT+'icone-maskable-512.png')
def square(im,s=700,bg=BG):
    c=Image.new('RGB',(s,s),bg);r=min(s/im.width,s/im.height);x=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS);c.paste(x,((s-x.width)//2,(s-x.height)//2));return c
def cov(im,w,h):
    r=max(w/im.width,h/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS);x=(im.width-w)//2;y=(im.height-h)//2;return im.crop((x,y,x+w,y+h))
save('p_acai.jpg',cov(C.crop((725,20,1284,580)),700,700),86)
save('p_trufado.jpg',cov(T.crop((380,480,1284,1760)),700,700),86)
save('p_morango.jpg',cov(M.crop((0,600,1284,1560)),700,700),86)
save('hero.jpg',M.crop((0,560,1284,1560)),85)
save('sobre.jpg',T.resize((1000,int(T.height*1000/T.width))),84)
def grp(gid,name,mn,mx,ch):return {'id':gid,'name':name,'min':mn,'max':mx,'choices':[{'id':f'{gid}{i}','name':n,'price':p} for i,(n,p) in enumerate(ch)]}
ACOMP=['Paçoca','Leite em pó','Granola','M&M\'s','Chocobol','Aveia','Jujuba','Amendoim','Granulado preto','Granulado colorido','Sucrilhos','Cereal ball','Gotas de chocolate preto','Gotas de chocolate branco']
CALDA=['Chocolate','Leite condensado','Caramelo','Morango','Tutti-frutti','Menta','Uva','Choco malte']
ADIC=[('Uva',2),('Morango',3),('Banana',2),('Leite condensado',1),('Nutella',4.5),('Creme de avelã',4),('Creme de leite ninho',4),('Ovomaltine',2),('Creme de chocolate',3.5)]
P=[]
def add(key,n,p,c,img,d,o=None):P.append(dict(id=uid(key),n=n,p=p,c=c,img='fotos/'+img,d=d,o=o or []))
for ml,pr in [(200,7.99),(300,11.99),(400,14.99),(500,16.99),(770,19.99)]:
    add(f'acai{ml}',f'Açaí {ml} ml',pr,'Açaí no copo','p_acai.jpg',f'Açaí cremoso de {ml} ml. Escolha os acompanhamentos grátis, a calda e os adicionais.',
      [grp('a','Acompanhamentos (grátis)',0,14,[(x,0) for x in ACOMP]),grp('b','Calda (grátis)',0,8,[(x,0) for x in CALDA]),grp('c','Adicionais (pagos)',0,9,ADIC)])
add('trufado','Trufado de açaí 500 ml',19.99,'Trufado de açaí','p_trufado.jpg','Creme de leite ninho, leite condensado, leite em pó e uva verde.')
for ml,pr in [(500,19.99),(300,15.99)]:
    add(f'morango{ml}',f'Morango do Amor {ml} ml',pr,'Morango do Amor','p_morango.jpg','Nutella original, leite condensado, leite em pó e morango fruta. Escolha o açaí.',
      [grp('s','Açaí da sua escolha',1,1,[(x,0) for x in ['Tradicional','Cupuaçu','Morango','Banana']])])
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
s=open(SRC+'index.html',encoding='utf8').read()
a=s.index('<style>.lfa-pov');e2=s.index('</script>',s.index('/*tub-km*/'))+9;s=s[:a]+s[e2:]
chips='<button type="button" data-filter="all" aria-pressed="true">Todos</button>'+''.join(f'<button type="button" data-filter="{slug(c)}" aria-pressed="false">{c}</button>' for c in cats)
s=re.sub(r'<div class="chips bt-chips".*?</div>(?=<div class="bt-grid">)','<div class="chips bt-chips" role="group" aria-label="Categorias">'+chips+'</div>',s,count=1,flags=re.S)
PLUS='<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-plus"><path d="M5 12h14"></path><path d="M12 5v14"></path></svg>'
def card(i,p):
    n=p['n'];d=p['d']
    return (f'<article class="bt-card rv" style="--dl:{(i%6)*0.06:.2f}s" data-item="true" data-cat="{slug(p["c"])}" data-text="{n} {d}"><div class="bt-card-img"><img src="{p["img"]}" alt="{n}" loading="lazy"/></div><div class="bt-card-body"><h3>{n}</h3><p>{d}</p><div class="bt-card-foot"><span class="price bt-price">{brl(p["p"])}</span><button type="button" class="add " data-add="{p["id"]}" data-name="{n}" data-price="{p["p"]}" aria-label="Adicionar {n} ao pedido">{PLUS}<span class="add-qty" hidden=""></span></button></div></div></article>')
grid='<div class="bt-grid">'+''.join(card(i,p) for i,p in enumerate(P))+'</div><p class="empty"'
s=re.sub(r'<div class="bt-grid">.*?</div><p class="empty"',lambda m:grid,s,count=1,flags=re.S)
menu={'notes':True,'upsell':[],'promos':[],'products':{p['id']:{'n':p['n'],'p':p['p'],'d':p['d'],'c':p['c'],'i':p['img'],'o':p['o']} for p in P}}
s=re.sub(r'(<script type="application/json" id="mvp-menu">).*?(</script>)',lambda m:m.group(1)+json.dumps(menu,ensure_ascii=False)+m.group(2),s,count=1,flags=re.S)
s,nc=re.subn(r'<div class="mvp-cta-row">.*?</div>','',s,count=1,flags=re.S);print('cta removido',nc)
DESC='Açaí & Prazer: o açaí mais gostoso da região. Cremoso, geladinho e irresistível, em Mangaratiba. Delivery de terça a domingo.'
R_=[('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.',DESC),
('Porto Velho · Aberto das 13h30 às 20h30','Mangaratiba · Cremoso e geladinho'),
('O açaí mais viciante de Porto Velho.','Mais que sabor, é prazer!'),
('Garrafas de 300 ml em 7 sabores cremosos e o combo 2 açaí com taxa grátis até 5 km. Peça pelo site e receba rápido.','Açaí no copo de 200 a 770 ml, trufado de açaí e o Morango do Amor. Monte do seu jeito e peça pelo site.'),
('Aberto todos os dias · 13h30 às 20h30','Terça a domingo · 14h às 22h'),
('<strong>Entrega e Retirada</strong>','<strong>Delivery em Mangaratiba</strong>'),
('Mordida de tubarão em cada gole','Mais que sabor, é prazer'),
('O Açaí do Tubarão é o açaí mais viciante de Porto Velho. São garrafas de 300 ml em 7 sabores irresistíveis, como Nutella com Ninho, Ninho com morango e açaí com mousse de maracujá ou cupuaçu, sempre geladas e cremosas. Entrega rápida, aberto das 13h30 às 20h30, e taxa grátis em pedidos de 2 açaí até 5 km. Peça já o seu!','O Açaí & Prazer é o açaí mais gostoso da região: cremoso, geladinho e irresistível. Escolha o tamanho, os acompanhamentos grátis, as caldas e os adicionais, ou peça o Trufado de Açaí e o Morango do Amor. Atendemos de terça a domingo, com delivery em Mangaratiba. Peça pelo site!'),
('<span><a href="https://www.google.com/maps/search/?api=1&amp;query=Av.+Mamor%C3%A9+5220+Porto+Velho+RO" target="_blank" rel="noopener" style="color:inherit">Av. Mamoré, 5220 · Esperança da Comunidade, Porto Velho - RO</a></span>','<span><a href="https://www.google.com/maps/search/?api=1&amp;query=Ibicu%C3%AD+Mangaratiba+RJ" target="_blank" rel="noopener" style="color:inherit">Ibicuí, Mangaratiba - RJ · ao lado da pracinha</a></span>'),
('Av. Mamoré, 5220 · Esperança da Comunidade, Porto Velho - RO','Ibicuí, Mangaratiba - RJ'),
('<span>Aberto todos os dias · 13h30 às 20h30</span>','<span>Terça a domingo · 14h às 22h</span>'),
('5569993906216','5521972515052'),
('Açaí do Tubarão','Açaí & Prazer'),('t_logo.jpg','hero.jpg'),('t_tigela.jpg','sobre.jpg')]
for a_,b_ in R_:
    if a_ not in s:print('FALTOU',a_[:60])
    s=s.replace(a_,b_)
s=s.replace('Tubarão','Açaí & Prazer').replace('tubarão','Açaí & Prazer').replace('tub','apr')
print('restos index:',[m.group(0) for m in re.finditer(r'.{30}(?i:tub|porto velho|mamor[eé]|13h30|ldc).{30}',s)][:6])
open(OUT+'index.html','w',encoding='utf8').write(s)
def jrep(p,marker,obj):
    j=p.index(marker)+(len(marker) if marker.endswith('>') else len(marker)-1);o,e=json.JSONDecoder().raw_decode(p[j:]);return p[:j]+json.dumps(obj,ensure_ascii=False)+p[j+e:]
p=open(SRC+'painel.html',encoding='utf8').read()
store={"name":"Açaí & Prazer","logo":"fotos/logo.png","wa":"5521972515052","niche":"","demo":False,"cfg":{"open":True,"fee":0,"min":0,"eta":"30-45 min"},"coupons":[],"inbox":[],"orders":[],"panel":{"hide":[],"labels":{},"links":[],"style":"","cls":"pnl","button":True},"products":[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":True} for x in P]}
p=jrep(p,'id="mvp-store">',store)
p=jrep(p,'DEF={',{x['id']:x['o'] for x in P});p=jrep(p,'NAMES={',{x['id']:x['n'] for x in P});p=jrep(p,'OPT={',{x['id']:{"n":"","o":[]} for x in P})
p=p.replace('CID="Porto Velho - RO"','CID="Mangaratiba - RJ"').replace('PREMIO0="1 copo de açaí de 300 ml grátis"','PREMIO0="1 açaí de 300 ml grátis"')
p=p.replace('Açaí do Tubarão','Açaí & Prazer').replace('Painel Tubarão','Painel Açaí & Prazer').replace('Tubarão','Açaí & Prazer').replace('5569993906216','5521972515052').replace('tub','apr')
print('restos painel:',[m.group(0) for m in re.finditer(r'.{25}(?i:tub|porto velho).{25}',p)][:6])
open(OUT+'painel.html','w',encoding='utf8').write(p)
for d in ('adm','admin'):
    x=open(SRC+d+'/index.html',encoding='utf8').read().replace('Açaí do Tubarão','Açaí & Prazer');open(OUT+d+'/index.html','w',encoding='utf8').write(x)
for f in ('sw.js','painel-sw.js','manifest.webmanifest','painel.webmanifest'):
    x=open(SRC+f,encoding='utf8').read()
    x=x.replace('tub-v17','apr-v1').replace('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.',DESC)
    x=x.replace('Açaí do Tubarão','Açaí & Prazer').replace('Painel Tubarão','Painel Açaí & Prazer').replace('Tubarão','Açaí & Prazer').replace('tub','apr')
    open(OUT+f,'w',encoding='utf8').write(x)
base=R+'acaieprazer/alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b).hexdigest(),'size':len(b)})
json.dump({'name':'acaieprazer','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(R+'acaieprazer/manifest.json','w'),indent=1)
print('ok',len(fl))
