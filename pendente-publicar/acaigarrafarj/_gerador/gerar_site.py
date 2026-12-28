# Gera o pacote do site "Açaí na Garrafa" (Feira Grande-AL) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo rjg_), função de push (rjg-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'acaigarrafarj/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Açaí na Garrafa .RJ';WA='5521985216622';IG='acainagarrafa.rj';PFX='rjg'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'acaigarrafarj-'+k))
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
lg=L0.convert('RGBA');m=Image.new('L',lg.size,0);ImageDraw.Draw(m).ellipse((0,0,lg.width-1,lg.height-1),fill=255);lg.putalpha(m)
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
# ---------- cardápio
# cardápio: por enquanto paçoca e mousse de morango com Nutella (R$ 15,00 cada); os outros sabores entram quando o dono mandar
C3='Garrafinha 300 ml'
PROD=[dict(k='morango',n='Açaí com Morango · 300 ml',p=18.0,c=C3,d='Garrafinha de 300 ml: açaí cremoso com creme de morango.',o=[],av=True),
 dict(k='maracuja',n='Maracujá · 300 ml',p=18.0,c=C3,d='Garrafinha de 300 ml: creme de maracujá com sementinhas, bem geladinho.',o=[],av=True),
 dict(k='acai-maracuja',n='Açaí com Maracujá · 300 ml',p=18.0,c=C3,d='Garrafinha de 300 ml: açaí cremoso com creme de maracujá.',o=[],av=True)]
def foto(chave,f):
    # fotos do dono (1344x1664, 4:5), garrafa na mesma posição nas três: recorte quadrado com a garrafa inteira
    im=Image.open(H+'/fontes/foto_%s.jpg'%chave).convert('RGB');S=1300;x0=665-S//2;y0=940-S//2
    n_='p_%s-v1.jpg'%chave;save(n_,im.crop((x0,y0,x0+S,y0+S)).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=x['av']))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='garrafinhas de açaí de 300 ml, cremosas e preparadas com carinho. Queimados/RJ. Entregas em Queimados e região via moto uber (por conta do cliente). Terça a sábado, das 9h às 18h. Peça pelo site.'
HORA='Ter a sáb 9h–18h · Seg e dom fechado'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Peça o seu e se apaixone!'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Açaí cremoso, saboroso e preparado com carinho, em garrafinhas de 300 ml. Peça pelo site.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Peça o seu e se apaixone!</h2>'),
      ('<span>Loja delivery</span>','<span>Queimados - RJ</span>'),('Loja delivery','Queimados - RJ'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/banner.jpg'),
      ('1 garrafa de 500 ml grátis','1 garrafinha grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>O Açaí na Garrafa traz açaí cremoso, saboroso e preparado com carinho, em garrafinhas de 300 ml. Fazemos entregas em Queimados e região via moto uber, por conta do cliente. Atendemos de terça a sábado, das 9h às 18h. Peça o seu e se apaixone!</p>',s)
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
mm=re.search(r'(id="mvp-menu">)(.*?)(</script>)',s,re.S);menu=json.loads(mm.group(2));menu['products']={p['id']:{'n':p['n'],'p':p['p'],'d':p['d'],'c':p['c'],'i':p['img'],'o':p['o']} for p in P}
s=s[:mm.start(2)]+json.dumps(menu,ensure_ascii=False)+s[mm.end(2):]
s=prefixo(textos(s));s=s.replace('rjg-v1','rjg-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)
# ---------- seção "Festas e eventos" (informações das artes enviadas pelo dono) + as duas artes
for a_,n_ in (('arte_festas','festas-eventos-v1.jpg'),('arte_encomendas','encomendas-v1.jpg')):
    im_=Image.open(H+'/fontes/%s.jpg'%a_).convert('RGB');im_=im_.resize((900,int(im_.height*900/im_.width)),Image.LANCZOS);save(n_,im_,88)
_wa_txt='Olá! Quero um orçamento de garrafinhas para festas e eventos.'
from urllib.parse import quote as _q
festas=('<section id="festas" class="wrap bt-about"><div class="bt-cell bt-about-copy rv"><span class="bt-tag">Festas e eventos</span><h2>Garrafinhas para festas &amp; eventos</h2>'
 '<p>Com ou sem personalização, em garrafinhas de 200 ml. Sabores: <strong>Maracujá, Morango e Açaí puro</strong>. Perfeitas para aniversários, inaugurações, chá revelação e eventos em geral.</p>'
 '<p><strong>Personalização:</strong> de acordo com o tema escolhido. Prazo médio de 5 dias para a produção dos adesivos.</p>'
 '<p><strong>Encomendas:</strong> pedido mínimo de 30 garrafinhas, com no mínimo 15 dias de antecedência.</p>'
 '<a class="bt-btn" href="https://wa.me/'+WA+'?text='+_q(_wa_txt)+'" target="_blank" rel="noopener noreferrer">Pedir orçamento no WhatsApp</a>'
 '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:28px"><img src="fotos/festas-eventos-v1.jpg" alt="Garrafinhas para festas e eventos, 200 ml" loading="lazy" style="width:100%;border-radius:18px"><img src="fotos/encomendas-v1.jpg" alt="Personalização e encomendas: maracujá, morango e açaí puro" loading="lazy" style="width:100%;border-radius:18px"></div></div></section>')
_k='</section></div><div class="mvp-cta-row">'
assert s.count(_k)==1
s=s.replace(_k,'</section>'+festas+'</div><div class="mvp-cta-row">')
open(OUT+'index.html','w',encoding='utf8').write(s)
# ---------- painel.html
p=open(SS+'painel.html',encoding='utf8').read()
def jget(t,marker):
    j=t.index(marker)+(len(marker) if marker.endswith('>') else len(marker)-1);o,e=json.JSONDecoder().raw_decode(t[j:]);return j,e,o
def jrep(t,marker,obj):
    j,e,_=jget(t,marker);return t[:j]+json.dumps(obj,ensure_ascii=False)+t[j+e:]
j,e,store=jget(p,'id="mvp-store">');store['name']=NOME;store['wa']=WA;store['products']=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
p=p[:j]+json.dumps(store,ensure_ascii=False)+p[j+e:]
p=jrep(p,'DEF={',{x['id']:x['o'] for x in P});p=jrep(p,'NAMES={',{x['id']:x['n'] for x in P});p=jrep(p,'OPT={',{x['id']:{"n":"","o":[]} for x in P})
p=prefixo(textos(p));pass
open(OUT+'painel.html','w',encoding='utf8').write(p)
for f in ('adm/index.html','admin/index.html','sw.js','painel-sw.js','manifest.webmanifest','painel.webmanifest'):
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('rjg-v1','rjg-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-rjg-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Açaí na Garrafa .RJ: cardápio inicial (3 sabores de 300 ml, preço provisório). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.rjg_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'acaigarrafarj','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
