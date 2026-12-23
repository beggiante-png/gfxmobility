# Gera o pacote do site "HM Açaí na Garrafa" a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo hma_), função de push (alo-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'acaihm/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='HM Açaí na Garrafa';WA='5587981798710';IG='hmacai.br';PFX='hma'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'acaihm-'+k))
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
Image.open(H+'/fontes/topo.jpg').convert('RGB').resize((1800,int(1800*1152/2048)),Image.LANCZOS).save(OUT+'fotos/topo.jpg',quality=86,optimize=True)
# ---------- cardápio
# cada sabor tem tamanhos com preços diferentes: o produto vale o menor tamanho e o grupo "Tamanho" soma a diferença
def brlv(v):return ('%.2f'%v).replace('.',',')
def tamanho(sz):
    base=sz[0][1];return {'id':'tm','name':'Tamanho','min':1,'max':1,'choices':[{'id':'tm%d'%i,'name':l,'price':round(p-base,2)} for i,(l,p) in enumerate(sz)]}
CT1='Açaí na garrafa 300 ml';CT2='Açaí na garrafa 500 ml';CT3='Açaí na bacia';CT4='Batata gourmet 300 g';CT5='Batata gourmet 500 g'
ADIC=[('Leite em pó',2),('Leite condensado',2),('Paçoca',2),('Creme de morango',3),('Nutella',4)]
def g_adic():return [{'id':'ad','name':'Adicione mais sabor','min':0,'max':5,'choices':[{'id':'ad%d'%i,'name':n_,'price':p_} for i,(n_,p_) in enumerate(ADIC)]}]
SAB=[('original','Original','Açaí, leite em pó e leite condensado.',11.90,15.90),('morango','Morango','Açaí, leite em pó, leite condensado e creme de morango.',13.90,18.90),
 ('pacoca','Paçoca','Açaí, leite em pó, leite condensado e paçoca.',13.90,18.90),('nutella','Nutella','Açaí, leite em pó, leite condensado e Nutella.',16.90,21.90)]
PROD=[]
for k,n,d,p3,p5 in SAB:PROD.append(dict(k=k+'-300',n=n+' · 300 ml',p=p3,c=CT1,d='Açaí na garrafa de 300 ml. '+d,o=g_adic(),av=True))
for k,n,d,p3,p5 in SAB:PROD.append(dict(k=k+'-500',n=n+' · 500 ml',p=p5,c=CT2,d='Açaí na garrafa de 500 ml. '+d,o=g_adic(),av=True))
ACB=['Amendoim','Paçoca','Leite em pó','Leite condensado','Granola','Bis'];ACN=['Paçoca','Leite em pó','Banana','Bis','Amendoim','Granola']
def g_bacia(n,lista):return [{'id':'ac','name':'Escolha até %d acompanhamentos'%n,'min':0,'max':n,'choices':[{'id':'ac%d'%i,'name':n_,'price':0} for i,n_ in enumerate(lista)]},
    {'id':'ax','name':'Adicione + sabor (+ R$ 2,00 cada)','min':0,'max':6,'choices':[{'id':'ax%d'%i,'name':n_,'price':2} for i,n_ in enumerate(lista)]}]
PROD+=[dict(k='bacia-500',n='Açaí na bacia · Monte do seu jeito · 500 ml',p=14.90,c=CT3,d='Açaí na bacia de 500 ml com até 4 acompanhamentos à sua escolha.',o=g_bacia(4,ACB),av=True),
 dict(k='bacia-300',n='Açaí na bacia · Monte do seu jeito · 300 ml',p=12.50,c=CT3,d='Açaí na bacia de 300 ml com até 2 acompanhamentos à sua escolha.',o=g_bacia(2,ACB),av=True),
 dict(k='morango-bacia-500',n='Açaí na bacia + creme de morango · 500 ml',p=19.90,c=CT3,d='Novidade: açaí na bacia de 500 ml com creme de morango e até 2 acompanhamentos.',o=g_bacia(2,ACN),av=True),
 dict(k='morango-bacia-300',n='Açaí na bacia + creme de morango · 300 ml',p=14.99,c=CT3,d='Novidade: açaí na bacia de 300 ml com creme de morango e até 2 acompanhamentos.',o=g_bacia(2,ACN),av=True),
 dict(k='pacoca-bacia-500',n='Açaí na bacia + creme de paçoca · 500 ml',p=19.90,c=CT3,d='Novidade: açaí na bacia de 500 ml com creme de paçoca e até 2 acompanhamentos.',o=g_bacia(2,ACN),av=True),
 dict(k='pacoca-bacia-300',n='Açaí na bacia + creme de paçoca · 300 ml',p=14.99,c=CT3,d='Novidade: açaí na bacia de 300 ml com creme de paçoca e até 2 acompanhamentos.',o=g_bacia(2,ACN),av=True)]
BT=[('calabresa','Calabresa','Batata frita crocante, calabresa, catupiry e queijo ralado.',13.90,21.90),('cheddar','Cheddar e bacon','Batata frita crocante, cheddar cremoso, bacon crocante e queijo ralado.',15.90,24.90),
 ('explosao','Explosão HM','Batata frita crocante, calabresa, cheddar cremoso, bacon crocante, catupiry e queijo ralado.',18.90,29.90)]
for k,n,d,p3,p5 in BT:PROD.append(dict(k='bt300-'+k,n='Batata '+n+' · 300 g',p=p3,c=CT4,d=d+' Acompanha ketchup e maionese.',o=[],av=True))
for k,n,d,p3,p5 in BT:PROD.append(dict(k='bt500-'+k,n='Batata '+n+' · 500 g',p=p5,c=CT5,d=d+' Acompanha ketchup e maionese.',o=[],av=True))
# fotos: garrafas de 300/500 ml enviadas pelo dono (4:5). (arquivo, (topo, base, esquerda, direita) da garrafa, fração da altura do quadrado)
GAR={'original-300':('g300_original',(540,1590,510,925),0.72),'morango-300':('g300_morango',(420,1505,485,925),0.72),'pacoca-300':('g300_pacoca',(590,1580,580,990),0.72),'nutella-300':('g300_nutella',(645,1635,495,910),0.72),
 'original-500':('g500_a',(200,1690,420,990),0.92),'pacoca-500':('g500_pacoca',(95,1555,425,965),0.92),'nutella-500':('g500_nutella',(70,1685,400,1005),0.92),'morango-500':('g300_morango',(420,1505,485,925),0.90)}
CREME={'bacia-500':('c_bacia500',0.98),'bacia-300':('c_bacia300',0.80),'morango-bacia-500':('c_nov_morango',0.98),'morango-bacia-300':('c_nov_morango',0.80),'pacoca-bacia-500':('c_nov_pacoca',0.98),'pacoca-bacia-300':('c_nov_pacoca',0.80)}
def _pp(k,n):
    i=k%(2*n);return i if i<n else 2*n-1-i
def foto(chave,f):
    import numpy as np
    if chave in GAR:
        arq,(t,b,l,r),fill=GAR[chave];im=Image.open(H+'/fontes/%s.jpg'%arq).convert('RGB');W_,H_=im.size;S=min(int((b-t)/fill),H_);cy=(t+b)//2
        top=max(0,min(H_-S,cy-S//2));a=np.array(im)[top:top+S];pad=(S-W_)//2
        if pad>0:
            pr=S-W_-pad;Lp=np.stack([a[:,_pp(q,l-20)] for q in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-_pp(q,W_-r-20)] for q in range(pr)],1);a=np.concatenate([Lp,a,Rp],1)
        else:
            x0=max(0,min(W_-S,(l+r)//2-S//2));a=a[:,x0:x0+S]
        n_='p_%s.jpg'%chave;save(n_,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    if chave.startswith('bt'):   # fotos da batata enviadas pelo dono (4:5): quadrado com a bandeja e os molhos inteiros
        k=chave[6:];tam=chave[2:5];im=Image.open(H+'/fontes/'+('bt500_%s.jpg'%k if tam=='500' else 'bt_%s.jpg'%k)).convert('RGB');W_,H_=im.size
        n_='p_bt%s-%s.jpg'%(tam,k);save(n_,im.crop((0,H_-W_,W_,H_)).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    BM={'bacia-300':('bm_300','p_bacia2-300'),'bacia-500':('bm_500','p_bacia2-500'),'morango-bacia-300':('bn_morango','p_novmorango'),'morango-bacia-500':('bn_morango','p_novmorango-500'),'pacoca-bacia-300':('bp_300','p_npacoca-300'),'pacoca-bacia-500':('bp_500','p_npacoca-500')}
    if chave in BM:   # fotos das bacias enviadas pelo dono (4:5): quadrado com a bacia inteira
        arq,nome=BM[chave];im=Image.open(H+'/fontes/%s.jpg'%arq).convert('RGB');W_,H_=im.size
        box=(0,H_-W_,W_,H_)
        if chave=='morango-bacia-500':box=(135,420,135+1180,420+1180)   # aproxima: a bacia de 500 ml aparece maior que a de 300 ml
        n_=nome+'.jpg';save(n_,im.crop(box).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    if chave in CREME:
        if chave in CREME:arq,esc=CREME[chave];im=Image.open(H+'/fontes/%s.png'%arq).convert('RGB')
        else:
            tam=chave[2:5];arq='c_bt%s_%s'%(tam,chave[6:]);im=Image.open(H+'/fontes/%s.png'%arq).convert('RGB');w0,h0=im.size;im=im.crop((int(w0*0.02),int(h0*0.07),int(w0*0.98),int(h0*0.92)));esc=0.98 if tam=='500' else 0.86
        bg=Image.new('RGB',(900,900),(250,244,236));w=int(900*esc);h=int(im.height*w/im.width);cp=im.resize((w,h),Image.LANCZOS)
        m=Image.new('L',cp.size,255);d_=ImageDraw.Draw(m)
        for q in range(14):d_.rectangle((q,q,cp.width-1-q,cp.height-1-q),outline=int(255*q/14))
        bg.paste(cp,((900-w)//2,(900-h)//2),m);n_='p_%s.jpg'%chave;save(n_,bg,90);return 'fotos/'+n_
    return 'fotos/p_logo.jpg'
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=True))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí na garrafa, açaí na bacia e batata gourmet. Delivery e retirada, aberto 24 horas. Peça pelo site.'
HORA='Aberto 24 horas'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Seu açaí, do nosso jeito.'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Açaí cremoso na garrafa, açaí na bacia para montar do seu jeito e batata gourmet. O melhor açaí da região, com delivery e retirada. Peça pelo site.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Seu açaí, do nosso jeito</h2>'),
      ('<span>Loja delivery</span>','<span>R. Joel Nunes Queiroz, 82 · Delivery e retirada</span>'),('Loja delivery','R. Joel Nunes Queiroz, 82 · Delivery e retirada'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo.jpg'),
      ('1 garrafa de 500 ml grátis','1 garrafa de 300 ml grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>A HM Açaí na Garrafa serve açaí cremoso na garrafa de 300 e 500 ml, açaí na bacia para montar do seu jeito e batata gourmet com cheddar, bacon e calabresa. Aberto 24 horas, com delivery e retirada na Rua Joel Nunes Queiroz, 82. Peça pelo site!</p>',s)
    s=s.replace('Açaí na Garrafa',NOME).replace('HM HM','HM')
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
s=prefixo(textos(s));s=s.replace('hma-v28','hma-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)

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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('hma-v29','hma-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-hma-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- HM Açaí na Garrafa: cardápio inicial (garrafas, bacia e batata gourmet). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.hma_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'acaihm','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
