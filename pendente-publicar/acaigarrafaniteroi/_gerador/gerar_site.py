# Gera o pacote do site "Açaí na Garrafa" (Feira Grande-AL) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo nit_), função de push (nit-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'acaigarrafaniteroi/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Açaí na Garrafa Niterói';WA='5533999406039';IG='acainagarrafaniteroi';PFX='nit'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'acaigarrafaniteroi-'+k))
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
Image.open(H+'/fontes/topo.jpg').convert('RGB').resize((1800,1013),Image.LANCZOS).save(OUT+'fotos/topo-v3.jpg',quality=86,optimize=True)
# ---------- cardápio
# cardápio: por enquanto paçoca e mousse de morango com Nutella (R$ 15,00 cada); os outros sabores entram quando o dono mandar
C1='Sabores simples';C2='Sabores combinados'
B_='leite Ninho e leite condensado'
SABS=[('tradicional','Tradicional','Leite Ninho e leite condensado.',C1),('ovomaltine','Ovomaltine','Ovomaltine, '+B_+'.',C1),('negresco','Negresco','Negresco, '+B_+'.',C1),
 ('creme-ninho','Creme de Ninho','Creme de Ninho, '+B_+'.',C1),('creme-nutella','Creme de Nutella','Creme de Nutella, '+B_+'.',C1),('creme-morango','Creme de Morango','Creme de morango, '+B_+'.',C1),
 ('creme-amendoim','Creme de Amendoim','Creme de amendoim, '+B_+'.',C1),
 ('nutella-negresco','Nutella + Negresco','Nutella, Negresco, '+B_+'.',C2),('ninho-negresco','Creme de Ninho + Negresco','Creme de Ninho, Negresco, '+B_+'.',C2),
 ('morango-negresco','Creme de Morango + Negresco','Creme de morango, Negresco, '+B_+'.',C2),('nutella-ninho','Nutella + Creme de Ninho','Creme de Nutella, creme de Ninho, '+B_+'.',C2),
 ('nutella-morango','Nutella + Creme de Morango','Creme de morango, Nutella, '+B_+'.',C2),('nutella-amendoim','Nutella + Creme de Amendoim','Creme de amendoim, Nutella, '+B_+'.',C2),
 ('ninho-morango','Creme de Ninho + Creme de Morango','Creme de Ninho, creme de morango, '+B_+'.',C2)]
def _desc(d):return 'Açaí na garrafa. Ingredientes: '+(d[0].lower()+d[1:] if d[0]=='C' else d)
C3='Garrafa 300 ml · R$ 15,00';C5='Garrafa 500 ml · R$ 20,00'
PROD=[dict(k=k,n=n+' · 300 ml',p=15.0,c=C3,d=_desc(d),o=[],av=True) for k,n,d,c in SABS]+[dict(k=k+'-500',n=n+' · 500 ml',p=20.0,c=C5,d=_desc(d),o=[],av=True) for k,n,d,c in SABS]
# fotos do dono (4:5, 1408x1760) das garrafas de 300 ml: (topo, base, esquerda, direita) da garrafa
BOX={'ninho-morango':(285,1625,440,965),'nutella-morango':(255,1590,425,985),'nutella-amendoim':(255,1530,370,895),'morango-negresco':(300,1560,465,940),'ninho-morango-500':(135,1700,355,920),'nutella-morango-500':(190,2020,294,849),'nutella-amendoim-500':(100,1695,340,810),'morango-negresco-500':(220,1884,302,855),'nutella-ninho':(280,1610,380,960),'ninho-negresco-500':(118,1956,282,876),'creme-amendoim-500':(87,1946,251,901),'nutella-negresco-500':(115,1650,355,925),'creme-ninho-500':(105,1750,335,955),'creme-nutella-500':(143,1884,261,891),'creme-morango-500':(61,1971,246,891),'tradicional-500':(105,1655,325,915),'ovomaltine-500':(165,1790,375,935),'negresco-500':(175,1730,360,930),'tradicional':(365,1560,465,940),'ovomaltine':(270,1530,490,930),'negresco':(365,1555,465,960),'creme-ninho':(490,1745,340,795),'creme-nutella':(365,1560,465,940),'creme-morango':(365,1560,465,940),'creme-amendoim':(517,1775,321,827),'nutella-negresco':(395,1560,465,945),'ninho-negresco':(310,1560,440,960)}
def _pp(k,n):
    i=k%(2*n);return i if i<n else 2*n-1-i
def foto(chave,f):
    import os
    import numpy as np
    from PIL import ImageFilter as _IF
    _e500=chave.endswith('-500')
    src=H+'/fontes/foto_%s.jpg'%chave.replace('-500','_500')
    if chave.endswith('-500') and not os.path.exists(src):src=H+'/fontes/foto_%s.jpg'%chave[:-4];chave=chave[:-4]
    if not os.path.exists(src):return 'fotos/p_logo.jpg'
    im=Image.open(src).convert('RGB');W_,H_=im.size;t,b,l,r=BOX[chave]
    # escala pela LARGURA da garrafa: todas as de 300 ml ficam do mesmo tamanho (31% do quadro) e as de 500 ml maiores (33%)
    S=max(int((r-l)/(0.33 if _e500 else 0.31)),int((b-t)/0.92));cx=(l+r)//2;cy=(t+b)//2
    x0=cx-S//2;y0=cy-S//2
    # completa o que faltar fora da foto (esticando as bordas e desfocando), para o recorte quadrado nunca cortar a garrafa
    P=S//2+40;arr=np.array(im);pad=np.pad(arr,((P,P),(P,P),(0,0)),mode='edge');big=Image.fromarray(pad)
    bl=np.array(big.filter(_IF.GaussianBlur(40))).astype(float);m=np.ones(pad.shape[:2]);m[P:P+H_,P:P+W_]=0
    m=np.array(Image.fromarray((m*255).astype(np.uint8)).filter(_IF.GaussianBlur(30))).astype(float)/255;m[P+30:P+H_-30,P+30:P+W_-30]=0
    out=(pad.astype(float)*(1-m[...,None])+bl*m[...,None]).astype(np.uint8)
    a=out[y0+P:y0+P+S,x0+P:x0+P+S]
    n_='p_%s-v3.jpg'%chave;save(n_,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=x['av']))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí na garrafa em 14 sabores, de 300 ml (R$ 15,00) e 500 ml (R$ 20,00). Niterói - RJ. Todos os dias das 13h às 18h. Peça pelo site.'
HORA='Todos os dias 13h–18h'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Açaí de verdade, no seu jeito!'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Açaí na garrafa em 14 sabores, de 300 ml ou 500 ml. Escolha o seu e peça pelo site.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Açaí de verdade, no seu jeito!</h2>'),
      ('<span>Loja delivery</span>','<span>Niterói - RJ</span>'),('Loja delivery','Niterói - RJ'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo-v3.jpg'),
      ('1 garrafa de 500 ml grátis','1 garrafa grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>O Açaí na Garrafa serve açaí de verdade, no seu jeito: 14 sabores entre tradicional, Ovomaltine, Negresco, cremes de Ninho, Nutella, morango e amendoim e combinações, em garrafas de 300 ml (R$ 15,00) e 500 ml (R$ 20,00). Funcionamos todos os dias das 13h às 18h. Peça já o seu pelo site!</p>',s)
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
s=prefixo(textos(s));s=s.replace('nit-v28','nit-v3');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)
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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('nit-v29','nit-v3');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-nit-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Açaí na Garrafa Niterói: cardápio inicial (14 sabores, 300 ml R$ 15,00 e 500 ml R$ 20,00). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.nit_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'acaigarrafaniteroi','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
