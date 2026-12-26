# Gera o pacote do site "GV Açaí Gourmet" a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo gva_), função de push (gva-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'acaigvgourmet/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='GV Açaí Gourmet';WA='5585998210226';IG='gv_acai_gourmet';PFX='gva'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'acaigvgourmet-'+k))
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
Image.open(H+'/fontes/topo.jpg').convert('RGB').resize((1800,1013),Image.LANCZOS).save(OUT+'fotos/topo.jpg',quality=86,optimize=True)
# ---------- cardápio
# cardápio: 7 sabores em dois tamanhos (500 ml e 300 ml), cada tamanho é um produto separado, como no cardápio de papel
C3='Açaí na garrafa 300 ml';C2='Açaí na garrafa 200 ml'
SAB=[('morango','Morango','sabor morango.'),('maracuja','Maracujá','sabor maracujá.'),('pacoca','Paçoca','sabor paçoca.'),('ninho','Ninho','sabor Ninho.'),('avela','Creme de avelã','sabor creme de avelã.')]
PROD=[dict(k='combo-casal',n='Combo Casal',p=43.0,c='Combos',d='Porque o amor também pede açaí! 2 açaís na garrafa + batata recheada de 300 g, por apenas R$ 43,00.',
  o=[{'id':'cs','name':'Escolha os 2 sabores das garrafas','min':2,'max':2,'choices':[{'id':'cs%d'%i,'name':n_,'price':0} for i,n_ in enumerate(['Morango','Maracujá','Paçoca','Ninho','Creme de avelã'])]}],av=True)]
for cat,pr,sz in [(C3,17,'300 ml'),(C2,13,'200 ml')]:
    for k,n,d in SAB:PROD.append(dict(k=k+'-'+sz[:3],n=n+' · '+sz,p=float(pr),c=cat,d='Açaí na garrafa de %s, gelado e cremoso, '%sz+d,o=[],av=True))
for k,n,pr in (('batata-p','Batata frita P',15.0),('batata-m','Batata frita M',20.0)):
    PROD.append(dict(k=k,n=n,p=pr,c='Batata frita',d='Porção de batata frita, ' + ('tamanho P.' if k.endswith('-p') else 'tamanho M.'),o=[],av=True))
# fotos do dono (garrafa de 200 ml): (topo, base, esquerda, direita) da garrafa na foto
BOX3={'morango':(530,1595,525,885),'maracuja':(530,1595,525,885),'avela':(530,1595,525,885),'ninho':(530,1595,525,885),'pacoca':(530,1595,525,885)}
BOX={'morango':(705,1520,545,845),'pacoca':(650,1535,545,845),'ninho':(565,1590,525,850),'avela':(760,1565,530,875),'maracuja':(645,1570,540,865)}
def _pp(k,n):
    i=k%(2*n);return i if i<n else 2*n-1-i
def foto(chave,f):
    if chave=='combo-casal':   # arte do combo (post do Instagram da loja), quadrada
        im=Image.open(H+'/fontes/combo_casal.jpg').convert('RGB');n_='p_combo-casal-2.jpg';save(n_,im.resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    if chave.startswith('batata'):   # fotos da batata P e M enviadas pelo dono (4:5): quadrado com a caixa inteira; a M ocupa mais do quadro
        im=Image.open(H+'/fontes/batata_%s.jpg'%chave[-1]).convert('RGB');W_,H_=im.size;S=W_;top=H_-S-60
        cr=im.crop((0,H_-S-120,S,H_-120)) if chave.endswith('-m') else im.crop((0,top,S,top+S))   # M: foto cheia, de perto; P: recorte mais aberto
        n_='p_%s-4.jpg'%chave;save(n_,cr.resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    import os
    import numpy as np
    k,tam=chave.rsplit('-',1);src=H+'/fontes/g%s_%s.jpg'%(tam,k);bx=(BOX3 if tam=='300' else BOX)
    if tam not in('200','300') or k not in bx or not os.path.exists(src):return 'fotos/p_logo.jpg'
    im=Image.open(src).convert('RGB');W_,H_=im.size;t,b,l,r=bx[k];fac=W_/1408;t,b,l,r=[int(v*fac) for v in (t,b,l,r)]
    S=min(int((b-t)/{'200':0.62,'300':0.84}[tam]),H_);cy=(t+b)//2;top=max(0,min(H_-S,cy-S//2));a=np.array(im)[top:top+S];pad=(S-W_)//2
    if pad>0:
        pr=S-W_-pad;Lp=np.stack([a[:,_pp(q,max(2,l-20))] for q in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-_pp(q,max(2,W_-r-20))] for q in range(pr)],1);a=np.concatenate([Lp,a,Rp],1)
    else:
        x0=max(0,min(W_-S,(l+r)//2-S//2));a=a[:,x0:x0+S]
    n_='p_%s-%s-2.jpg'%(k,tam);save(n_,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=x['av']))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí na garrafa de 200 e 300 ml em 5 sabores. Delivery em Brejo Santo - CE, todos os dias das 6h às 23h. Peça pelo site.'
HORA='Todos os dias 6h–23h'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','O melhor da cidade'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Açaí gourmet na garrafa de 200 e 300 ml, gelado e cremoso, em 5 sabores. Peça pelo site e receba em casa.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Açaí gourmet, o melhor da cidade</h2>'),
      ('<span>Loja delivery</span>','<span>Brejo Santo - CE · Delivery</span>'),('Loja delivery','Brejo Santo - CE · Delivery'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo.jpg'),
      ('1 garrafa de 500 ml grátis','1 garrafa de 300 ml grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>A GV Açaí Gourmet serve açaí na garrafa gelado e cremoso, em 200 e 300 ml, nos sabores morango, maracujá, paçoca, Ninho e creme de avelã. Delivery em Brejo Santo, todos os dias das 6h às 23h. Peça pelo site!</p>',s)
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
s=prefixo(textos(s));s=s.replace('gva-v28','gva-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*botao-dourado*/.add{background:linear-gradient(135deg,#ffe58a,#f5b800 55%,#c98f00)!important;color:#2a1500!important;box-shadow:0 2px 10px #f5b80066,inset 0 0 0 1px #fff3b8aa!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)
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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('gva-v29','gva-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-gva-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- GV Açaí Gourmet: cardápio inicial (5 sabores em 200 ml e 300 ml). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.gva_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'acaigvgourmet','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
