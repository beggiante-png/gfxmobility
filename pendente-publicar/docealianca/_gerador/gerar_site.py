# Gera o pacote do site "Açaí na Garrafa" (Feira Grande-AL) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo dal_), função de push (dal-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'docealianca/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Doce Aliança Sucos e Açaí';WA='5512992199748';IG='docealianca_acai';PFX='dal'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'docealianca-'+k))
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
Image.open(H+'/fontes/banner.jpg').convert('RGB').resize((1800,int(1800*1088/1967)),Image.LANCZOS).save(OUT+'fotos/topo-v2.jpg',quality=88,optimize=True)
# ---------- cardápio
# cardápio: por enquanto paçoca e mousse de morango com Nutella (R$ 15,00 cada); os outros sabores entram quando o dono mandar
# ---------- cardápio da Doce Aliança
def _g(i,n,mn,mx,ch):return {'id':i,'name':n,'min':mn,'max':mx,'choices':[{'id':'%s%d'%(i,k),'name':c,'price':pr} for k,(c,pr) in enumerate(ch)]}
# cardápio do dono: garrafas de 300 ml (R$ 14 a 16) e "monte o seu açaí" (300/500 ml, puro ou com 2 acompanhamentos); adicionais extras do cardápio
EXTRAS=_g('ex','Adicionais extras (opcional)',0,8,[('Leite condensado',2.0),('Leite em pó',2.0),('Confete',2.0),('Paçoca',2.0),('Creme de Ninho',3.0),('Creme de Morango',3.0),('Chocobol',3.0),('Creme Chocomalte',5.0)])
ACOMP=_g('ac','Acompanhamentos inclusos (escolha até 2)',1,2,[(x,0) for x in ('Leite condensado','Leite em pó','Confete','Paçoca')])
CG='Açaí na garrafa · 300 ml';CC='Monte o seu açaí'
GAR=[('g-leite-condensado','Açaí com Leite Condensado',16.0,'Açaí na garrafa com leite condensado.'),('g-leite-em-po','Açaí com Leite em Pó',16.0,'Açaí na garrafa com leite em pó.'),('g-creme-morango','Açaí com Creme de Morango',16.0,'Açaí na garrafa com creme de morango.'),('g-creme-ninho','Açaí com Creme de Ninho',16.0,'Açaí na garrafa com creme de ninho.'),('g-puro','Açaí Puro',14.0,'Açaí puro, cremoso e gelado, na garrafa.')]
PROD=[dict(k=k,n=n+' · 300 ml',p=p,c=CG,d=d+' Garrafa de 300 ml.',o=[],av=True) for k,n,p,d in GAR]
PROD+=[dict(k='copo-300-puro',n='Açaí 300 ml · Puro',p=13.0,c=CC,d='Açaí puro de 300 ml. Acrescente adicionais se quiser.',o=[EXTRAS],av=True),
 dict(k='copo-300-acomp',n='Açaí 300 ml · com 2 acompanhamentos',p=15.0,c=CC,d='Açaí de 300 ml com 2 acompanhamentos inclusos: leite condensado, leite em pó, confete ou paçoca.',o=[ACOMP,EXTRAS],av=True),
 dict(k='copo-500-puro',n='Açaí 500 ml · Puro',p=15.0,c=CC,d='Açaí puro de 500 ml. Acrescente adicionais se quiser.',o=[EXTRAS],av=True),
 dict(k='copo-500-acomp',n='Açaí 500 ml · com 2 acompanhamentos',p=19.0,c=CC,d='Açaí de 500 ml com 2 acompanhamentos inclusos: leite condensado, leite em pó, confete ou paçoca.',o=[ACOMP,EXTRAS],av=True)]
def _quadrado(c):
    import numpy as np
    from PIL import ImageFilter as _IF
    w,h=c.size;T=max(w,h);arr=np.array(c);px=(T-w)//2;py=(T-h)//2
    pad=np.pad(arr,((py,T-h-py),(px,T-w-px),(0,0)),mode='edge');bl=np.array(Image.fromarray(pad).filter(_IF.GaussianBlur(max(10,T//20)))).astype(float)
    m=np.ones((T,T));m[py:py+h,px:px+w]=0;m=np.array(Image.fromarray((m*255).astype(np.uint8)).filter(_IF.GaussianBlur(8))).astype(float)/255;m[py+10:py+h-10,px+10:px+w-10]=0
    return Image.fromarray((pad*(1-m[...,None])+bl*m[...,None]).astype(np.uint8))
def foto(chave,f):
    # fotos do dono (folha dos 5 sabores de 500 ml): garrafa inteira, mesmo enquadramento, card em pé (9:16)
    import os
    from PIL import ImageFilter as _IF
    src=H+'/fontes/t_%s.png'%chave
    if not os.path.exists(src):return 'fotos/p_logo.jpg'
    c=Image.open(src).convert('RGB');w,h=c.size;ww=int(h*9/16);x0=(w-ww)//2
    c=c.crop((x0,0,x0+ww,h)).resize((720,1280),Image.LANCZOS).filter(_IF.UnsharpMask(radius=2,percent=60,threshold=2))
    n_='p_%s-v3.jpg'%chave;save(n_,c,92);return 'fotos/'+n_
P=[]
for x in PROD:
    P.append(dict(id=uid(x['n']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=x['av']))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí na garrafa de 300 ml (de R$ 14,00 a R$ 16,00) e açaí para montar do seu jeito, em 300 ml e 500 ml. Jacareí - SP. Todos os dias das 15h às 22h, com delivery. Peça pelo site.'
HORA='Todos os dias 15h–22h'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Confia ao Senhor as tuas obras, e os teus planos serão bem-sucedidos. Provérbios 16:3'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Açaí cremoso na garrafa e para montar do seu jeito, com sucos naturais. Peça pelo site e receba em casa.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Açaí cremoso, feito com carinho</h2>'),
      ('<span>Loja delivery</span>','<span>Jacareí - SP</span>'),('Loja delivery','Jacareí - SP'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo-v2.jpg'),
      ('1 garrafa de 500 ml grátis','1 garrafa grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>A Doce Aliança Sucos e Açaí serve açaí cremoso na garrafa de 300 ml (leite condensado, leite em pó, creme de morango, creme de ninho e açaí puro) e o açaí para montar do seu jeito, em 300 ml ou 500 ml, com acompanhamentos e adicionais. Atendemos em Jacareí, todos os dias, das 15h às 22h, com delivery. Faça o seu pedido!</p>',s)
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
s=prefixo(textos(s));s=s.replace('dal-v1','dal-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)
s=s.replace('2048/1152','1967/1088').replace('</style></head>','/*foto-vertical*/.bt-card-img img{aspect-ratio:9/16!important}.pm-media{aspect-ratio:auto!important;height:min(48vh,420px)}.pm-media img{width:100%;height:100%;object-fit:contain!important;background:#22073a}</style></head>',1)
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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('dal-v29','dal-v8').replace('dal-v29','dal-v3').replace('dal-v29','dal-v3').replace('dal-v1','dal-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-dal-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Doce Aliança Sucos e Açaí: cardápio (garrafas de 300 ml e monte o seu açaí). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.dal_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'docealianca','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
