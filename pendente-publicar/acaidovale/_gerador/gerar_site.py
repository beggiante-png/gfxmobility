# Gera o pacote do site "Açaí do Vale" (Timbó-SC) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo adv_), função de push (adv-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'acaidovale/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Açaí do Vale';WA='5547992931463';IG='acaidovale_oficial0';PFX='adv'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'acaidovale-'+k))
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
Image.open(H+'/fontes/topo.jpg').convert('RGB').resize((1800,844),Image.LANCZOS).save(OUT+'fotos/topo.jpg',quality=86,optimize=True)
# ---------- cardápio
# cada sabor tem tamanhos com preços diferentes: o produto vale o menor tamanho e o grupo "Tamanho" soma a diferença
def brlv(v):return ('%.2f'%v).replace('.',',')
def tamanho(sz):
    base=sz[0][1];return {'id':'tm','name':'Tamanho','min':1,'max':1,'choices':[{'id':'tm%d'%i,'name':l,'price':round(p-base,2)} for i,(l,p) in enumerate(sz)]}
CT='Açaí'
SAB=[('tradicional','Açaí tradicional','Açaí cremoso e geladinho com leite em pó e leite condensado.',[('200 ml',12),('300 ml',18),('500 ml',21)]),
('mousse-maracuja','Açaí com mousse de maracujá','Açaí cremoso e geladinho com mousse de maracujá.',[('200 ml',14),('300 ml',22),('500 ml',25)]),
('avela-mousse','Açaí com creme de avelã e mousse de maracujá','Açaí cremoso e geladinho com creme de avelã e mousse de maracujá.',[('200 ml',16.9),('300 ml',26),('500 ml',28)])]
PROD=[]
for i,tam in enumerate(['200 ml','300 ml','500 ml']):
    for k,n,d,sz in SAB:
        pr=dict(sz)[tam]
        PROD.append(dict(k=k+'-'+tam[:3],n=n+' · '+tam,p=float(pr),c='Açaí '+tam,d=d,o=[],av=True))
# fotos enviadas pelo dono. Cada foto vira um quadrado em que a garrafa ocupa uma fração da altura que depende do tamanho
# (500 ml maior que 300 ml, maior que 200 ml), para dar para ver que a de 500 ml é a maior. Os lados e as sobras são completados
# com o próprio fundo da foto (faixa do fundo espelhada, sem desfoque).
# k -> (topo, base, esquerda, direita da garrafa na foto, em pixels)
BOX={'tradicional-200':(420,1500,515,895),'mousse-maracuja-200':(400,1490,523,885),'avela-mousse-200':(418,1510,528,884),
 'tradicional-300':(733,1844,297,673),'mousse-maracuja-300':(333,1980,252,797),'avela-mousse-300':(327,1975,252,797),
 'tradicional-500':(50,1710,455,935),'avela-mousse-500':(85,1695,455,945),'mousse-maracuja-500':(85,1700,455,935)}
FILL={'200':0.70,'300':0.84,'500':0.97}   # altura da garrafa / altura do quadrado
def _pp(k,n):
    i=k%(2*n);return i if i<n else 2*n-1-i
def _edge(a,pad,pr,l,r,W_):
    import numpy as np
    Lp=np.stack([a[:,_pp(k,l)] for k in range(pad,0,-1)],1) if pad>0 else a[:,:0]
    Rp=np.stack([a[:,W_-1-_pp(k,W_-r)] for k in range(pr)],1) if pr>0 else a[:,:0]
    return np.concatenate([Lp,a,Rp],1)
def foto(chave,f):
    import os
    import numpy as np
    src=H+'/fontes/foto_%s.jpg'%chave
    if chave not in BOX or not os.path.exists(src):return 'fotos/p_logo.jpg'
    im=Image.open(src).convert('RGB');W_,H_=im.size;t,b,l,r=BOX[chave];h=b-t;fill=FILL[chave[-3:]]
    S=int(h/fill);cy=(t+b)//2
    # altura: usa a foto toda se o quadrado for maior que ela (completa em cima/embaixo com o próprio fundo espelhado)
    a=np.array(im);top=cy-S//2
    if top<0 or top+S>H_:
        padt=max(0,-top);padb=max(0,top+S-H_);a=np.pad(a,((padt,padb),(0,0),(0,0)),mode='reflect');top+=padt
    a=a[top:top+S]
    pad=max(0,(S-W_)//2);pr=max(0,S-W_-pad)
    if pad>0 or pr>0:a=_edge(a,pad,pr,l-25,r+25,W_)
    elif S<W_:
        x0=(l+r)//2-S//2;x0=max(0,min(W_-S,x0));a=a[:,x0:x0+S]
    out=Image.fromarray(a).resize((1000,1000),Image.LANCZOS)
    n='p_%s-3.jpg'%chave;save(n,out,90);return 'fotos/'+n
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=True))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí cremoso e geladinho em copos de 200 ml, 300 ml e 500 ml. Delivery em Timbó e região. Peça pelo site.'
HORA='Seg a qui 15h–20h · Sex 15h–21h · Sáb 10h–18h · Dom 9h–18h'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Qualidade, sabor e cremosidade!'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Açaí tradicional e com mousse de maracujá, nos tamanhos de 200 ml, 300 ml e 500 ml. Escolha o seu, peça pelo site e receba em casa em Timbó e região.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Qualidade, sabor e cremosidade</h2>'),
      ('<span>Loja delivery</span>','<span>Timbó - SC · Delivery</span>'),('Loja delivery','Timbó - SC · Delivery'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo.jpg'),
      ('1 garrafa de 500 ml grátis','1 açaí de 300 ml grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>O Açaí do Vale é qualidade, sabor e cremosidade em cada copo: açaí tradicional e açaí com mousse de maracujá, nos tamanhos de 200 ml, 300 ml e 500 ml, geladinho e entregue em Timbó e região. Peça pelo site e receba em casa!</p>',s)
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
s=prefixo(textos(s));s=s.replace('adv-v28','adv-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2320/1088!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2320/1088!important}}</style>',1)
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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('adv-v29','adv-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-adv-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Açaí do Vale (Timbó-SC): cardápio inicial (3 sabores com 3 tamanhos). As opções de tamanho ficam no próprio site. Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.adv_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'acaidovale','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
