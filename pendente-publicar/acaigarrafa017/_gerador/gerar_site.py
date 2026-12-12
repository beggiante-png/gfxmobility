# Gera o pacote do site Açaí de Garrafa 017 (modelo: pacote do Açaí do Tubarão atual). Rodar: python3 gerar_site.py
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaidotubarao/alterados/.vercel/output/static/'
OUT=R+'acaigarrafa017/alterados/.vercel/output/static/'
if os.path.exists(R+'acaigarrafa017/alterados'):shutil.rmtree(R+'acaigarrafa017/alterados')
os.makedirs(OUT+'fotos');os.makedirs(OUT+'adm');os.makedirs(OUT+'admin')
shutil.copy(SRC+'../config.json',OUT+'../config.json')
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'g017-'+k))
L0=Image.open(H+'/fontes/logo_origem.jpg').convert('RGB')
BG=(24,10,40)
def save(n,im,q=86):im.convert('RGB').save(OUT+'fotos/'+n,quality=q,optimize=True)
lg=L0.crop((226,14,1058,846)).convert('RGBA');m=Image.new('L',lg.size,0);ImageDraw.Draw(m).ellipse((0,0,lg.width-1,lg.height-1),fill=255);lg.putalpha(m)
lg.resize((512,512),Image.LANCZOS).save(OUT+'fotos/logo.png')
def icon(s,pad):
    c=Image.new('RGB',(s,s),(59,15,107));t=s-2*pad;x=lg.resize((t,t),Image.LANCZOS);c.paste(x,(pad,pad),x);return c
icon(192,8).save(OUT+'icone-192.png');icon(512,20).save(OUT+'icone-512.png');icon(512,80).save(OUT+'icone-maskable-512.png')
def square(im,s=700,bg=BG):
    c=Image.new('RGB',(s,s),bg);r=min(s/im.width,s/im.height);x=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS);c.paste(x,((s-x.width)//2,(s-x.height)//2));return c
def cov(im,w,h):
    r=max(w/im.width,h/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS);x=(im.width-w)//2;y=(im.height-h)//2;return im.crop((x,y,x+w,y+h))
sq=square(lg.convert('RGB'),700,BG) if False else None
_l=Image.new('RGB',(700,700),BG);_x=lg.resize((620,620),Image.LANCZOS);_l.paste(_x,(40,40),_x);pass
_h=Image.new('RGB',(1000,1000),BG);_y=lg.resize((900,900),Image.LANCZOS);_h.paste(_y,(50,50),_y);save('hero.jpg',_h,86)
save('sobre.jpg',_l.resize((1000,1000)),84)
def grp(gid,name,mn,mx,ch):return {'id':gid,'name':name,'min':mn,'max':mx,'choices':[{'id':f'{gid}{i}','name':n,'price':p} for i,(n,p) in enumerate(ch)]}
_l=Image.new('RGB',(700,700),BG);_x=lg.resize((620,620),Image.LANCZOS);_l.paste(_x,(40,40),_x);save('p_gar.jpg',_l,86)
P=[]
def add(key,n,p,c,img,d,o=None):P.append(dict(id=uid(key),n=n,p=p,c=c,img='fotos/'+img,d=d,o=o or []))
ADIC=lambda: [grp('ad',"Adicionais (3 inclusos)",0,3,[('Creme de avelã',0),('Creme de ninho',0),('Leite em pó',0),('Leite condensado',0),('Paçoca',0)])]
add('g300','Açaí de garrafa 300 ml',16.0,'Açaí de garrafa','p_gar.jpg','Açaí gourmet na garrafa de 300 ml, feito na hora. Inclui 3 adicionais à sua escolha.',ADIC())
add('g500','Açaí de garrafa 500 ml',20.0,'Açaí de garrafa','p_gar.jpg','Açaí gourmet na garrafa de 500 ml, feito na hora. Inclui 3 adicionais à sua escolha.',ADIC())
add('guar','Guaraná da Amazônia 500 ml',25.0,'Guaraná da Amazônia','p_gar.jpg','Tradicional. Pó de guaraná, castanha de caju, amendoim torrado, xarope, leite em pó e banana. Sabor único e muito mais energia!')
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
s=s.replace('https://www.instagram.com/acaidotubarao01/','https://www.instagram.com/acaidegarrafa017/')
DESC='Açaí de Garrafa 017: açaí gourmet de verdade, feito na hora, em Tanabi-SP. Peça pelo site, com delivery.'
R_=[('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.',DESC),
('Porto Velho · Aberto das 13h30 às 20h30','Tanabi-SP · Delivery'),
('O açaí mais viciante de Porto Velho.','Açaí gourmet de verdade, feito na hora.'),
('Garrafas de 300 ml em 7 sabores cremosos e o combo 2 açaí com taxa grátis até 5 km. Peça pelo site e receba rápido.','Açaí de garrafa em 300 ml e 500 ml com 3 adicionais inclusos, e Guaraná da Amazônia. Peça pelo site e receba rápido.'),
('Aberto todos os dias · 13h30 às 20h30','Ter 18h30–23h45 · Qui 18h30–23h · Sex e sáb 18h30–23h59 · Dom 13h30–23h'),
('<strong>Entrega e Retirada</strong>','<strong>Delivery</strong>'),
('Mordida de tubarão em cada gole','Gourmet de verdade, feito na hora'),
('O Açaí do Tubarão é o açaí mais viciante de Porto Velho. São garrafas de 300 ml em 7 sabores irresistíveis, como Nutella com Ninho, Ninho com morango e açaí com mousse de maracujá ou cupuaçu, sempre geladas e cremosas. Entrega rápida, aberto das 13h30 às 20h30, e taxa grátis em pedidos de 2 açaí até 5 km. Peça já o seu!','O Açaí de Garrafa 017 é gourmet de verdade, feito na hora, em Tanabi-SP. A garrafa de 300 ml custa R$ 16 e a de 500 ml, R$ 20, com 3 adicionais inclusos: creme de avelã, creme de ninho, leite em pó, leite condensado ou paçoca. Também temos o Guaraná da Amazônia, de 500 ml, por R$ 25. Taxa de entrega de R$ 5. Abrimos terça, quinta, sexta, sábado (a partir das 18h30) e domingo (a partir das 13h30); fechado às segundas e quartas. Peça pelo site!'),
('<span><a href="https://www.google.com/maps/search/?api=1&amp;query=Av.+Mamor%C3%A9+5220+Porto+Velho+RO" target="_blank" rel="noopener" style="color:inherit">Av. Mamoré, 5220 · Esperança da Comunidade, Porto Velho - RO</a></span>','<span>Loja delivery</span>'),
('Av. Mamoré, 5220 · Esperança da Comunidade, Porto Velho - RO','Loja delivery'),
('<span>Aberto todos os dias · 13h30 às 20h30</span>','<span>Ter 18h30–23h45 · Qui 18h30–23h · Sex e sáb 18h30–23h59 · Dom 13h30–23h</span>'),
('5569993906216','5517974003437'),
('Açaí do Tubarão','Açaí de Garrafa 017'),('t_logo.jpg','hero.jpg'),('t_tigela.jpg','sobre.jpg')]
for a_,b_ in R_:
    if a_ not in s:print('FALTOU',a_[:60])
    s=s.replace(a_,b_)
s=s.replace('Tubarão','Açaí de Garrafa 017').replace('tubarão','Açaí de Garrafa 017').replace('tub','agf')
print('restos index:',[m.group(0) for m in re.finditer(r'.{30}(?i:tub|porto velho|mamor[eé]|13h30|ldc).{30}',s)][:6])
s=re.sub(r',w\.products\.some\(p=>p&&/mousse de maracuj/i\.test\(p\.name\|\|""\)\)\|\|w\.products\.push\(\{id:"a00f5716.*?available:!0\}\)','',s,count=1,flags=re.S)
assert 'a00f5716' not in s
s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}</style>',1)
open(OUT+'index.html','w',encoding='utf8').write(s)
def jrep(p,marker,obj):
    j=p.index(marker)+(len(marker) if marker.endswith('>') else len(marker)-1);o,e=json.JSONDecoder().raw_decode(p[j:]);return p[:j]+json.dumps(obj,ensure_ascii=False)+p[j+e:]
p=open(SRC+'painel.html',encoding='utf8').read()
store={"name":"Açaí de Garrafa 017","logo":"fotos/logo.png","wa":"5517974003437","niche":"","demo":False,"cfg":{"open":True,"fee":5,"min":0,"eta":"30-45 min"},"coupons":[],"inbox":[],"orders":[],"panel":{"hide":[],"labels":{},"links":[],"style":"","cls":"pnl","button":True},"products":[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":True} for x in P]}
p=jrep(p,'id="mvp-store">',store)
p=jrep(p,'DEF={',{x['id']:x['o'] for x in P});p=jrep(p,'NAMES={',{x['id']:x['n'] for x in P});p=jrep(p,'OPT={',{x['id']:{"n":"","o":[]} for x in P})
p=p.replace('CID="Porto Velho - RO"','CID="Tanabi - SP"').replace('PREMIO0="1 copo de açaí de 300 ml grátis"','PREMIO0="1 garrafa de 300 ml grátis"')
p=p.replace('Açaí do Tubarão','Açaí de Garrafa 017').replace('Painel Tubarão','Painel Açaí de Garrafa 017').replace('Tubarão','Açaí de Garrafa 017').replace('5569993906216','5517974003437').replace('tub','agf')
print('restos painel:',[m.group(0) for m in re.finditer(r'.{25}(?i:tub|porto velho).{25}',p)][:6])
open(OUT+'painel.html','w',encoding='utf8').write(p)
for d in ('adm','admin'):
    x=open(SRC+d+'/index.html',encoding='utf8').read().replace('Açaí do Tubarão','Açaí de Garrafa 017');open(OUT+d+'/index.html','w',encoding='utf8').write(x)
for f in ('sw.js','painel-sw.js','manifest.webmanifest','painel.webmanifest'):
    x=open(SRC+f,encoding='utf8').read()
    x=x.replace('tub-v17','agf-v1').replace('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.',DESC)
    x=x.replace('Açaí do Tubarão','Açaí de Garrafa 017').replace('Painel Tubarão','Painel Açaí de Garrafa 017').replace('Tubarão','Açaí de Garrafa 017').replace('tub','agf')
    open(OUT+f,'w',encoding='utf8').write(x)
base=R+'acaigarrafa017/alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b).hexdigest(),'size':len(b)})
json.dump({'name':'acaigarrafa017','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(R+'acaigarrafa017/manifest.json','w'),indent=1)
print('ok',len(fl))
