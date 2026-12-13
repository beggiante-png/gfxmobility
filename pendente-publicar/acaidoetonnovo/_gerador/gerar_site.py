# Gera o pacote do site Açaí do Eton (modelo: pacote do Açaí do Tubarão atual). Rodar: python3 gerar_site.py
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaidotubarao/alterados/.vercel/output/static/'
OUT=R+'acaidoetonnovo/alterados/.vercel/output/static/'
if os.path.exists(R+'acaidoetonnovo/alterados'):shutil.rmtree(R+'acaidoetonnovo/alterados')
os.makedirs(OUT+'fotos');os.makedirs(OUT+'adm');os.makedirs(OUT+'admin')
shutil.copy(SRC+'../config.json',OUT+'../config.json')
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'eton-'+k))
L0=Image.open(H+'/fontes/logo_origem.jpg').convert('RGB')
BG=(24,10,40)
def save(n,im,q=86):im.convert('RGB').save(OUT+'fotos/'+n,quality=q,optimize=True)
lg=L0.crop((0,0,256,256)).convert('RGBA');m=Image.new('L',lg.size,0);ImageDraw.Draw(m).ellipse((0,0,lg.width-1,lg.height-1),fill=255);lg.putalpha(m)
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
from PIL import Image as _I
def fc(fn,box,w=800,h=800):
    im=_I.open(H+'/fontes/'+fn).convert('RGB').crop(box);return cov(im,w,h)
save('p_garr.jpg',fc('f_garr.png',(49,1070,1237,1960)),86)
save('p_copo.jpg',fc('f_copo.png',(49,1703,1237,2384)),86)
save('hero.jpg',fc('f_hero.png',(49,757,1237,1880),1000,1000),86)
save('sobre.jpg',fc('f_casa.png',(122,486,1164,1077),1000,700),84)
SAB=[('Maracujá',0),('Morango',0),('Nutella',0),('Leite condensado',0),('Ovomaltine',0),('Ninho',0),('Paçoca',0),
('Casadinho · Mousse de Morango com Nutella',0),('Casadinho · Ninho com Nutella',0),('Casadinho · Mousse de Morango com Ninho',0),('Casadinho · Mousse de Maracujá com Ninho',0),('Casadinho · Mousse de Maracujá com Nutella',0)]
SD='Escolha o sabor: Maracujá (mousse de maracujá), Morango (mousse de morango), Nutella, Leite condensado com leite em pó, Ovomaltine com leite condensado, Ninho ou Paçoca. Também temos os casadinhos mousse com 2 sabores.'
for ml,pr in ((300,14.0),(500,18.0)):
    add(f'gar{ml}',f'Açaí na garrafinha {ml} ml',pr,'Açaí na garrafinha','p_garr.jpg',SD,[grp('sab','Sabor',1,1,SAB)])
FR=[('Morango',0),('Banana',0),('Kiwi',0)]
CP=[('Creme de ninho',0),('Paçoca',0),('Choco ball',0),('Leite condensado',0),('Doce de leite',0),('Leite em pó',0),("M&M's",0),('Ovomaltine',0),('Mousse de limão',0),('Mousse de morango',0),('Mousse de maracujá',0),('Nutella',2),('Granola',0)]
CD='Monte do seu jeito: escolha as frutas e os complementos à vontade. A Nutella é um adicional de R$ 2,00.'
for ml,pr,nm in ((300,14.0,'300 ml'),(400,16.0,'400 ml'),(500,18.0,'500 ml'),(700,24.0,'700 ml'),(1000,34.0,'1 litro')):
    add(f'copo{ml}',f'Açaí no copo {nm}',pr,'Açaí no copo','p_copo.jpg',CD,[grp('fr','Frutas',0,3,FR),grp('cp','Complementos',0,13,CP)])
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
s=s.replace('https://www.instagram.com/acaidotubarao01/','https://www.instagram.com/acaido_eton/')
DESC='Açaí do Eton: seu açaí favorito em Espera Feliz - MG. Copos e garrafinhas com delivery grátis. Peça pelo site.'
R_=[('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.',DESC),
('Porto Velho · Aberto das 13h30 às 20h30','Espera Feliz - MG · Delivery grátis'),
('O açaí mais viciante de Porto Velho.','Seu açaí favorito em Espera Feliz - MG.'),
('Garrafas de 300 ml em 7 sabores cremosos e o combo 2 açaí com taxa grátis até 5 km. Peça pelo site e receba rápido.','Escolha entre copos e garrafinhas e receba com delivery grátis em Espera Feliz - MG e região.'),
('Aberto todos os dias · 13h30 às 20h30','Todos os dias 13h–21h'),
('<strong>Entrega e Retirada</strong>','<strong>Delivery</strong>'),
('Mordida de tubarão em cada gole','Seu açaí favorito em Espera Feliz'),
('O Açaí do Tubarão é o açaí mais viciante de Porto Velho. São garrafas de 300 ml em 7 sabores irresistíveis, como Nutella com Ninho, Ninho com morango e açaí com mousse de maracujá ou cupuaçu, sempre geladas e cremosas. Entrega rápida, aberto das 13h30 às 20h30, e taxa grátis em pedidos de 2 açaí até 5 km. Peça já o seu!','O Açaí do Eton é o seu açaí favorito em Espera Feliz - MG (Vila Klabin). Temos garrafinhas de 300 e 500 ml em 7 sabores, casadinhos mousse com 2 sabores e copos de 300 ml a 1 litro para você montar do seu jeito, com frutas e complementos. Delivery grátis, todos os dias das 13h às 21h. Peça pelo site!'),
('<span><a href="https://www.google.com/maps/search/?api=1&amp;query=Av.+Mamor%C3%A9+5220+Porto+Velho+RO" target="_blank" rel="noopener" style="color:inherit">Av. Mamoré, 5220 · Esperança da Comunidade, Porto Velho - RO</a></span>','<span>Vila Klabin, Espera Feliz - MG</span>'),
('Av. Mamoré, 5220 · Esperança da Comunidade, Porto Velho - RO','Vila Klabin, Espera Feliz - MG'),
('<span>Aberto todos os dias · 13h30 às 20h30</span>','<span>Todos os dias 13h–21h</span>'),
('5569993906216','5532998323485'),
('Açaí do Tubarão','Açaí do Eton'),('t_logo.jpg','hero.jpg'),('t_tigela.jpg','sobre.jpg')]
for a_,b_ in R_:
    if a_ not in s:print('FALTOU',a_[:60])
    s=s.replace(a_,b_)
s=s.replace('Tubarão','Açaí do Eton').replace('tubarão','Açaí do Eton').replace('tub','etn')
print('restos index:',[m.group(0) for m in re.finditer(r'.{30}(?i:tub|porto velho|mamor[eé]|13h30|ldc).{30}',s)][:6])
s=re.sub(r',w\.products\.some\(p=>p&&/mousse de maracuj/i\.test\(p\.name\|\|""\)\)\|\|w\.products\.push\(\{id:"a00f5716.*?available:!0\}\)','',s,count=1,flags=re.S)
assert 'a00f5716' not in s
s=s.replace('--primary:#5b1a9c;--secondary:#f5b800;--bg:#22073a;--text:#f4ecfb;--surface:#35104f;--on-primary:#ffffff;--on-secondary:#ffffff','--primary:#a6f23b;--secondary:#c084fc;--bg:#1a0530;--text:#f4ecfb;--surface:#2d0e4c;--on-primary:#1a0a2e;--on-secondary:#ffffff')
s=s.replace('</style>','/*tema-eton*/.add,.mvp-cta.solid,.bt-chips button[aria-pressed=true],.pm-add,.map-go,.logo-mark{background:linear-gradient(135deg,#b6f542,#8fd62a)!important;color:#1a0a2e!important;box-shadow:none!important}.bt-intro,.bt-intro *{color:#fff!important}.bt-intro .mvp-cta.solid{color:#1a0a2e!important}/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}</style>',1)
open(OUT+'index.html','w',encoding='utf8').write(s)
def jrep(p,marker,obj):
    j=p.index(marker)+(len(marker) if marker.endswith('>') else len(marker)-1);o,e=json.JSONDecoder().raw_decode(p[j:]);return p[:j]+json.dumps(obj,ensure_ascii=False)+p[j+e:]
p=open(SRC+'painel.html',encoding='utf8').read()
store={"name":"Açaí do Eton","logo":"fotos/logo.png","wa":"5532998323485","niche":"","demo":False,"cfg":{"open":True,"fee":0,"min":0,"eta":"30-45 min"},"coupons":[],"inbox":[],"orders":[],"panel":{"hide":[],"labels":{},"links":[],"style":"","cls":"pnl","button":True},"products":[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":True} for x in P]}
p=jrep(p,'id="mvp-store">',store)
p=jrep(p,'DEF={',{x['id']:x['o'] for x in P});p=jrep(p,'NAMES={',{x['id']:x['n'] for x in P});p=jrep(p,'OPT={',{x['id']:{"n":"","o":[]} for x in P})
p=p.replace('CID="Porto Velho - RO"','CID="Espera Feliz - MG"').replace('PREMIO0="1 copo de açaí de 300 ml grátis"','PREMIO0="1 garrafinha de 300 ml grátis"')
p=p.replace('Açaí do Tubarão','Açaí do Eton').replace('Painel Tubarão','Painel Açaí do Eton').replace('Tubarão','Açaí do Eton').replace('5569993906216','5532998323485').replace('tub','etn')
print('restos painel:',[m.group(0) for m in re.finditer(r'.{25}(?i:tub|porto velho).{25}',p)][:6])
open(OUT+'painel.html','w',encoding='utf8').write(p)
for d in ('adm','admin'):
    x=open(SRC+d+'/index.html',encoding='utf8').read().replace('Açaí do Tubarão','Açaí do Eton');open(OUT+d+'/index.html','w',encoding='utf8').write(x)
for f in ('sw.js','painel-sw.js','manifest.webmanifest','painel.webmanifest'):
    x=open(SRC+f,encoding='utf8').read()
    x=x.replace('tub-v17','etn-v1').replace('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.',DESC)
    x=x.replace('Açaí do Tubarão','Açaí do Eton').replace('Painel Tubarão','Painel Açaí do Eton').replace('Tubarão','Açaí do Eton').replace('tub','etn')
    open(OUT+f,'w',encoding='utf8').write(x)
base=R+'acaidoetonnovo/alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b).hexdigest(),'size':len(b)})
json.dump({'name':'acaidoetonnovo','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(R+'acaidoetonnovo/manifest.json','w'),indent=1)
print('ok',len(fl))
