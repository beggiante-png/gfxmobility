# Gera o pacote do site "Açaí na Garrafa" (Feira Grande-AL) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo rma_), função de push (rma-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'acairm/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='RM Açaí';WA='5581985451266';IG='rm.acai0204';PFX='rma'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'acairm-'+k))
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
# banner do topo: arte das novidades do dono, em 16:9, com as laterais completadas pelo próprio fundo
def _topo():
    import numpy as np
    from PIL import ImageFilter as _IF
    nv=Image.open(H+'/fontes/novidades.jpg').convert('RGB');h=1013;w=int(nv.width*h/nv.height);nv=nv.resize((w,h),Image.LANCZOS)
    W_=1800;arr=np.array(nv);px=(W_-w)//2;pad=np.pad(arr,((0,0),(px,W_-w-px),(0,0)),mode='edge');bl=np.array(Image.fromarray(pad).filter(_IF.GaussianBlur(40))).astype(float)
    wt=np.zeros(W_);wt[:px]=1;wt[px+w:]=1
    for i in range(60):wt[px+i]=max(wt[px+i],1-i/60);wt[px+w-1-i]=max(wt[px+w-1-i],1-i/60)
    o=Image.fromarray((pad*(1-wt[None,:,None])+bl*wt[None,:,None]).astype(np.uint8));o.save(OUT+'fotos/topo-v2.jpg',quality=88,optimize=True)
Image.open(H+'/fontes/banner.jpg').convert('RGB').resize((1800,1013),Image.LANCZOS).save(OUT+'fotos/topo-v2.jpg',quality=88,optimize=True)
# ---------- cardápio
# cardápio: por enquanto paçoca e mousse de morango com Nutella (R$ 15,00 cada); os outros sabores entram quando o dono mandar
# ---------- cardápio do RM Açaí (cardápio impresso + arte das novidades)
def _g(i,n,mn,mx,ch):return {'id':i,'name':n,'min':mn,'max':mx,'choices':[{'id':'%s%d'%(i,k),'name':c,'price':pr} for k,(c,pr) in enumerate(ch)]}
FRU=_g('fr','Escolha 2 frutas',0,2,[(x,0) for x in ('Morango','Banana','Kiwi','Uva')])
COB=_g('cb','Escolha 1 cobertura',0,1,[(x,0) for x in ('Leite condensado','Calda de morango','Calda de chocolate')])
ACO=_g('ac','Escolha 2 acompanhamentos',0,2,[(x,0) for x in ('Leite em pó','Farinha de amendoim','Granola','Aveia','Amendoim granulado','Farinha láctea',"MM's",'Chocoball','Sucrilhos')])
ADI=_g('ad','Adicionais extras (opcional)',0,3,[('Paçoca',1.0),('Jujuba',2.0),('Gotas de chocolate',3.0)])
CRE=_g('cr','Escolha o creme',1,1,[('Ninho com Nutella',0),('Cupuaçu',0)])
CA='Açaí no copo';CC='Cremes no copo';CG='Açaí na garrafa'
PROD=[]
for t,pr in (('P',10.0),('M',13.0),('G',18.0)):
    PROD.append(dict(k='acai-'+t,n='Açaí %s'%t,p=pr,c=CA,d='Açaí cremoso no copo, tamanho %s. Acompanha 5 itens: 2 frutas, 1 cobertura e 2 acompanhamentos.'%t,o=[FRU,COB,ACO,ADI],av=True))
for t,pr in (('P',13.0),('M',17.0),('G',23.0)):
    PROD.append(dict(k='creme-'+t,n='Creme %s'%t,p=pr,c=CC,d='Creme no copo, tamanho %s, de Ninho com Nutella ou Cupuaçu. Acompanha 5 itens: 2 frutas, 1 cobertura e 2 acompanhamentos.'%t,o=[CRE,FRU,COB,ACO,ADI],av=True))
GARR=[('g-tradicional','Açaí Tradicional'),('g-ninho','Açaí com Ninho'),('g-ninho-nutella-acai','Açaí com Ninho com Nutella'),('g-morango','Açaí com Creme de Morango'),('g-ninho-nutella','Ninho com Nutella'),('g-nutella','Nutella')]
for k,n in GARR:
    PROD.append(dict(k=k,n=n+' · garrafa',p=18.0,c=CG,d='Açaí na garrafa, sabor e praticidade para você.',o=[],av=True))
_BOT={'g-tradicional':(150,345),'g-ninho':(338,535),'g-ninho-nutella-acai':(522,705),'g-morango':(695,885),'g-ninho-nutella':(872,1060),'g-nutella':(1050,1250)}
def _quadrado(c):
    import numpy as np
    from PIL import ImageFilter as _IF
    w,h=c.size;T=max(w,h);arr=np.array(c);px=(T-w)//2;py=(T-h)//2
    pad=np.pad(arr,((py,T-h-py),(px,T-w-px),(0,0)),mode='edge');bl=np.array(Image.fromarray(pad).filter(_IF.GaussianBlur(max(10,T//22)))).astype(float)
    m=np.ones((T,T));m[py:py+h,px:px+w]=0;m=np.array(Image.fromarray((m*255).astype(np.uint8)).filter(_IF.GaussianBlur(8))).astype(float)/255;m[py+10:py+h-10,px+10:px+w-10]=0
    return Image.fromarray((pad*(1-m[...,None])+bl*m[...,None]).astype(np.uint8))
def foto(chave,f):
    if chave in _BOT:   # folha das garrafinhas enviada pelo dono: todas no mesmo enquadramento
        c=Image.open(H+'/fontes/gt_%d.png'%list(_BOT).index(chave)).convert('RGB').crop((20,25,480,485))
    else:   # açaí/creme no copo: folha enviada pelo dono (P, M e G na mesma escala)
        c=Image.open(H+'/fontes/ct_%d.png'%['acai-P','acai-M','acai-G','creme-P','creme-M','creme-G'].index(chave)).convert('RGB').crop((0,68,400,468))
    n_='p_%s-v3.jpg'%chave;save(n_,_quadrado(c).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=x['av']))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí no copo (P, M e G), cremes e açaí na garrafa. Paulista - PE. Delivery e retirada, de terça a domingo, das 12h às 22h. Peça pelo site.'
HORA='Ter a dom 12h–22h'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Sabor e praticidade para você!'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Açaí no copo, cremes e a novidade: açaí na garrafa. Monte o seu e peça pelo site.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Sabor e praticidade para você!</h2>'),
      ('<span>Loja delivery</span>','<span>Paulista - PE</span>'),('Loja delivery','Paulista - PE'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo-v2.jpg'),
      ('1 garrafa de 500 ml grátis','1 açaí grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>O RM Açaí serve açaí no copo, cremes de Ninho com Nutella e de Cupuaçu e, agora, açaí na garrafa. Você escolhe as frutas, a cobertura e os acompanhamentos. Atendemos de terça a domingo, das 12h às 22h, na Rua Beco da Galega, 1046, Aurora, Paulista - PE. Aceitamos cartões e Pix. Peça o seu!</p>',s)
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
s=prefixo(textos(s));s=s.replace('rma-v1','rma-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)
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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('rma-v29','rma-v32').replace('rma-v1','rma-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-rma-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Açaí na Garrafa .RJ: cardápio inicial (3 sabores de 300 ml, preço provisório). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.rma_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'acairm','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
