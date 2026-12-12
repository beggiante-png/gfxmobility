# Gera o pacote do site Elaine Açaiteria (modelo: pacote do Açaí do Tubarão atual). Rodar: python3 gerar_site.py
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaidotubarao/alterados/.vercel/output/static/'
OUT=R+'acaielaine/alterados/.vercel/output/static/'
if os.path.exists(R+'acaielaine/alterados'):shutil.rmtree(R+'acaielaine/alterados')
os.makedirs(OUT+'fotos');os.makedirs(OUT+'adm');os.makedirs(OUT+'admin')
shutil.copy(SRC+'../config.json',OUT+'../config.json')
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'elaine-'+k))
L0=Image.open(H+'/fontes/logo_origem.jpg').convert('RGB')
BG=(24,10,40)
def save(n,im,q=86):im.convert('RGB').save(OUT+'fotos/'+n,quality=q,optimize=True)
lg=L0.crop((224,91,1060,927)).convert('RGBA');m=Image.new('L',lg.size,0);ImageDraw.Draw(m).ellipse((0,0,lg.width-1,lg.height-1),fill=255);lg.putalpha(m)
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
UP='/root/.claude/uploads/5af9b44e-af43-5b9c-9b27-00bd09e815f9/'
PR=[('trunfado','Copo trunfado 400 ml',22.0,'Copos','a2892554','Escolha o sabor: vai o açaí e o creme que você escolher.',[grp('t',"Escolha o creme",1,1,[('Creme de ninho',0),('Creme de maracujá',0),('Creme de paçoca',0),('Creme de morango',0)])]),
('gnn','Garrafa Ninho/Nutella 300 ml',20.0,'Garrafas 300 ml','9013e1f7','Açaí, creme artesanal de ninho e Nutella. 300 ml.',[]),
('gmar','Garrafa Maracujá 300 ml',15.0,'Garrafas 300 ml','c17c53eb','Açaí e creme de maracujá artesanal. 300 ml.',[]),
('gpac','Garrafa Paçoca 300 ml',15.0,'Garrafas 300 ml','2b4a3953','Açaí e creme de paçoca cremoso. 300 ml.',[]),
('gnut','Garrafa Nutella 300 ml',18.0,'Garrafas 300 ml','5d78f494','Açaí e Nutella original. 300 ml.',[]),
('gcho','Garrafa Chocowafer crocante 300 ml',18.0,'Garrafas 300 ml','4c1b85e3','Açaí e creme com wafer crocante. 300 ml.',[]),
('gmal','Garrafa Maltine 300 ml',18.0,'Garrafas 300 ml','8d4f9419','Açaí e creme de Ovomaltine original. 300 ml.',[]),
('gnin','Garrafa Ninho 300 ml',15.0,'Garrafas 300 ml','40c32f83','Açaí e creme artesanal de ninho cremoso. 300 ml.',[]),
('gmor','Garrafa Morango 300 ml',15.0,'Garrafas 300 ml','7dde06da','Açaí e creme de morango cremoso. 300 ml.',[])]
for k,n,pr,c,fid,d,o in PR:
    fn='f_'+fid+'.png'
    if not os.path.exists(H+'/fontes/'+fn):shutil.copy(UP+fid+'-image.png',H+'/fontes/'+fn)
    im=_I.open(H+'/fontes/'+fn).convert('RGB');save('p_'+k+'.jpg',im.crop((0,303,1284,1587)).resize((800,800),Image.LANCZOS),86)
    add(k,n,pr,c,'p_'+k+'.jpg',d,o)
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
s=s.replace('https://www.instagram.com/acaidotubarao01/','https://www.instagram.com/elaine.acaiteriarm/')
DESC='Elaine Açaiteria: açaí na garrafa artesanal, cremoso e gelado, em Rolim de Moura - RO. Peça pelo site, com delivery.'
R_=[('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.',DESC),
('Porto Velho · Aberto das 13h30 às 20h30','Rolim de Moura - RO · Delivery 13h–20h'),
('O açaí mais viciante de Porto Velho.','Açaí artesanal, cremoso e gelado, na garrafa.'),
('Garrafas de 300 ml em 7 sabores cremosos e o combo 2 açaí com taxa grátis até 5 km. Peça pelo site e receba rápido.','Garrafas de 300 ml em vários sabores e o copo trunfado de 400 ml. Peça pelo site e receba rápido.'),
('Aberto todos os dias · 13h30 às 20h30','Delivery das 13h às 20h'),
('<strong>Entrega e Retirada</strong>','<strong>Delivery</strong>'),
('Mordida de tubarão em cada gole','Açaí na garrafa artesanal'),
('O Açaí do Tubarão é o açaí mais viciante de Porto Velho. São garrafas de 300 ml em 7 sabores irresistíveis, como Nutella com Ninho, Ninho com morango e açaí com mousse de maracujá ou cupuaçu, sempre geladas e cremosas. Entrega rápida, aberto das 13h30 às 20h30, e taxa grátis em pedidos de 2 açaí até 5 km. Peça já o seu!','A Elaine Açaiteria faz açaí na garrafa artesanal, cremoso e gelado, em Rolim de Moura - RO. Temos garrafas de 300 ml em sabores como Ninho, Morango, Maracujá, Paçoca, Nutella, Maltine e Chocowafer, além do copo trunfado de 400 ml com o creme que você escolher. Delivery das 13h às 20h. Peça pelo site!'),
('<span><a href="https://www.google.com/maps/search/?api=1&amp;query=Av.+Mamor%C3%A9+5220+Porto+Velho+RO" target="_blank" rel="noopener" style="color:inherit">Av. Mamoré, 5220 · Esperança da Comunidade, Porto Velho - RO</a></span>','<span>Loja delivery</span>'),
('Av. Mamoré, 5220 · Esperança da Comunidade, Porto Velho - RO','Loja delivery'),
('<span>Aberto todos os dias · 13h30 às 20h30</span>','<span>Delivery das 13h às 20h</span>'),
('5569993906216','5569993922505'),
('Açaí do Tubarão','Elaine Açaiteria'),('t_logo.jpg','hero.jpg'),('t_tigela.jpg','sobre.jpg')]
for a_,b_ in R_:
    if a_ not in s:print('FALTOU',a_[:60])
    s=s.replace(a_,b_)
s=s.replace('Tubarão','Elaine Açaiteria').replace('tubarão','Elaine Açaiteria').replace('tub','ela')
print('restos index:',[m.group(0) for m in re.finditer(r'.{30}(?i:tub|porto velho|mamor[eé]|13h30|ldc).{30}',s)][:6])
s=re.sub(r',w\.products\.some\(p=>p&&/mousse de maracuj/i\.test\(p\.name\|\|""\)\)\|\|w\.products\.push\(\{id:"a00f5716.*?available:!0\}\)','',s,count=1,flags=re.S)
assert 'a00f5716' not in s

BAIRROS=[(7,"Centro, Beira Rio, Olímpico, São Cristóvão, Boa Esperança, Cohab, Planalto, Centenário, Cidade Alta 1, Cidade Alta 2, Cidade Alta 3, Industrial, Jardim Tropical"),
(8,"Jatobá 1, Jatobá 2, Jequitibá, Nova Morada, Assis Barroso, Jardim das Oliveiras, Bom Jardim, Multirão, Buritis, Cidade Jardim, Loteamento Bela Vista, Loteamento Planalto (a partir da rua 12), Nova Aliança, Terapia Tropical, Carrocerias Cargo, Carrocerias Paiva"),
(9,"Hotel Pérola, Fiat, Mazzutti, Jardim dos Lagos, Loteamento Esplanada, Rua do Recreio, Nego do Guincho, NSA Metais"),
(12,"Farol, AABB, Adelaide, Jardim Eldorado, Parque de Exposições, Laticínios Miraella, Vila Celestino"),
(15,"Sherek, Aeroporto"),(18,"Pamonharia Bambu, Distriboi")]
BL=[{"n":n.strip(),"on":True,"fee":f} for f,t in BAIRROS for n in t.split(", ")]
open(R+'acaielaine/banco_bairros.sql','w',encoding='utf8').write("-- Bairros e taxas de entrega da Elaine Açaiteria (aparecem no site e no painel)\nupdate public.ela_store\n   set cfg = cfg || jsonb_build_object('bairros', $j$"+json.dumps(BL,ensure_ascii=False)+"$j$::jsonb),\n       updated_at = now()\n where id;\n")
BUSCA="""<script>/*bairros-busca*/(function(){var DEF=%s;var o=window.__mvpFillBairros;if(!o)return;
window.__mvpFillBairros=function(c){c=c||{};if(!(c.bairros&&c.bairros.length))c=Object.assign({},c,{bairros:DEF});return o(c)};
var s=document.querySelector("[data-cart-bairro]");if(!s){return}
var q=document.createElement("input");q.type="text";q.className="bq-in";q.placeholder="Digite para buscar o seu bairro";q.autocomplete="off";q.setAttribute("aria-label","Buscar bairro");
var ul=document.createElement("ul");ul.className="bq-ul";ul.hidden=true;
var lb0=s.closest("label"),al=document.querySelector("[data-cart-address]");al=al&&al.closest("label");if(lb0&&al&&lb0.parentNode===al.parentNode)lb0.parentNode.insertBefore(al,lb0);s.parentNode.insertBefore(q,s);s.parentNode.insertBefore(ul,s);s.style.display="none";
function nz(t){return String(t||"").normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").toLowerCase()}
function opts(){return Array.prototype.slice.call(s.options).filter(function(x){return x.value})}
function show(){var t=nz(q.value.trim()),l=opts().filter(function(x){return !t||nz(x.value).indexOf(t)>=0}).slice(0,60);
ul.innerHTML=l.length?l.map(function(x){var i=x.textContent.lastIndexOf(" · ");return'<li data-v="'+x.value.replace(/"/g,"&quot;")+'"><span>'+x.value+'</span><b>'+(i>=0?x.textContent.slice(i+3):"")+'</b></li>'}).join(""):'<li class="bq-no">Bairro não encontrado. Fale com a gente pelo WhatsApp.</li>';ul.hidden=false}
q.addEventListener("input",function(){if(s.value){s.value="";s.dispatchEvent(new Event("change",{bubbles:true}))}q.classList.remove("cart-err");show()});
q.addEventListener("focus",show);
ul.addEventListener("mousedown",function(e){e.preventDefault()});
ul.addEventListener("click",function(e){var li=e.target.closest("li[data-v]");if(!li)return;s.value=li.getAttribute("data-v");q.value=s.value;ul.hidden=true;q.classList.remove("cart-err");s.dispatchEvent(new Event("change",{bubbles:true}))});
q.addEventListener("blur",function(){setTimeout(function(){ul.hidden=true},120)});
s.focus=function(){q.focus()};s.scrollIntoView=function(a){q.scrollIntoView(a)};
new MutationObserver(function(){q.classList.toggle("cart-err",s.classList.contains("cart-err"))}).observe(s,{attributes:true,attributeFilter:["class"]});
new MutationObserver(function(){if(!s.value&&document.activeElement!==q)q.value=""}).observe(s,{childList:true});
var st=document.createElement("style");st.textContent=".bq-in{padding:10px 12px;border:1px solid var(--line);border-radius:12px;font:inherit;font-size:16px;background:var(--surface,#fff);color:inherit;width:100%%}.bq-in.cart-err{border-color:#e5484d}.bq-ul{list-style:none;margin:6px 0 0;padding:0;max-height:230px;overflow:auto;border:1px solid var(--line);border-radius:12px;background:var(--surface,#fff)}.bq-ul li{display:flex;justify-content:space-between;gap:10px;padding:11px 12px;border-bottom:1px solid var(--line);cursor:pointer;font-size:15px}.bq-ul li:last-child{border-bottom:0}.bq-ul li b{color:#d8b4fe;white-space:nowrap}.cart-addr small{color:#d8b4fe!important}.bq-ul .bq-no{cursor:default;color:var(--muted,#999)}";document.head.appendChild(st);
window.__mvpFillBairros(window.__mvpCfg||{});})();</script>"""%json.dumps(BL,ensure_ascii=False)
s=s.replace('</body>',BUSCA+'</body>',1) if False else s
s=s.replace('</body></html>',BUSCA+'</body></html>',1) if '</body></html>' in s else s.replace('</body>',BUSCA+'</body>',1)
s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}</style>',1)
open(OUT+'index.html','w',encoding='utf8').write(s)
def jrep(p,marker,obj):
    j=p.index(marker)+(len(marker) if marker.endswith('>') else len(marker)-1);o,e=json.JSONDecoder().raw_decode(p[j:]);return p[:j]+json.dumps(obj,ensure_ascii=False)+p[j+e:]
p=open(SRC+'painel.html',encoding='utf8').read()
store={"name":"Elaine Açaiteria","logo":"fotos/logo.png","wa":"5569993922505","niche":"","demo":False,"cfg":{"open":True,"fee":0,"min":0,"eta":"30-45 min"},"coupons":[],"inbox":[],"orders":[],"panel":{"hide":[],"labels":{},"links":[],"style":"","cls":"pnl","button":True},"products":[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":True} for x in P]}
p=jrep(p,'id="mvp-store">',store)
p=jrep(p,'DEF={',{x['id']:x['o'] for x in P});p=jrep(p,'NAMES={',{x['id']:x['n'] for x in P});p=jrep(p,'OPT={',{x['id']:{"n":"","o":[]} for x in P})
p=p.replace('CID="Porto Velho - RO"','CID="Rolim de Moura - RO"').replace('PREMIO0="1 copo de açaí de 300 ml grátis"','PREMIO0="1 garrafa de 300 ml grátis"')
p=p.replace('Açaí do Tubarão','Elaine Açaiteria').replace('Painel Tubarão','Painel Elaine Açaiteria').replace('Tubarão','Elaine Açaiteria').replace('5569993906216','5569993922505').replace('tub','ela')
print('restos painel:',[m.group(0) for m in re.finditer(r'.{25}(?i:tub|porto velho).{25}',p)][:6])
open(OUT+'painel.html','w',encoding='utf8').write(p)
for d in ('adm','admin'):
    x=open(SRC+d+'/index.html',encoding='utf8').read().replace('Açaí do Tubarão','Elaine Açaiteria');open(OUT+d+'/index.html','w',encoding='utf8').write(x)
for f in ('sw.js','painel-sw.js','manifest.webmanifest','painel.webmanifest'):
    x=open(SRC+f,encoding='utf8').read()
    x=x.replace('tub-v17','ela-v1').replace('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.',DESC)
    x=x.replace('Açaí do Tubarão','Elaine Açaiteria').replace('Painel Tubarão','Painel Elaine Açaiteria').replace('Tubarão','Elaine Açaiteria').replace('tub','ela')
    open(OUT+f,'w',encoding='utf8').write(x)
base=R+'acaielaine/alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b).hexdigest(),'size':len(b)})
json.dump({'name':'acaielaine','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(R+'acaielaine/manifest.json','w'),indent=1)
print('ok',len(fl))
