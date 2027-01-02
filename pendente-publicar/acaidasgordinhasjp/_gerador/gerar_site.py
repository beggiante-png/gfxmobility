# Gera o pacote do site "Açaí na Garrafa" (João Pessoa-PB) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo agj_), função de push (agj-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'acaidasgordinhasjp/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Açaí das Gordinhas JP';WA='5583986234903';IG='acaidasgordinhasjp';PFX='agj'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'acaidasgordinhasjp-'+k))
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
Image.open(H+'/fontes/banner.jpg').convert('RGB').resize((1800,int(1800*1056/2016)),Image.LANCZOS).save(OUT+'fotos/topo-v2.jpg',quality=88,optimize=True)
# ---------- cardápio
# cardápio: por enquanto paçoca e mousse de morango com Nutella (R$ 15,00 cada); os outros sabores entram quando o dono mandar
# ---------- cardápio
# cardápio do dono (story): 3 sabores, 300 ml e 500 ml. PREÇOS PROVISÓRIOS (a arte não traz): 300 ml R$ 15, 500 ml R$ 20
# cardápio do dono: 3 sabores; 300 ml R$ 17 e 500 ml R$ 20 (tamanho = opção, base 300 ml)
# cardápio do dono (arte de 17/09): garrafa 300 ml R$ 20, baby vulcões R$ 12 (massa + recheio), salada de frutas R$ 15
def _g(i,n,mn,mx,ch):return {'id':i,'name':n,'min':mn,'max':mx,'choices':[{'id':'%s%d'%(i,k),'name':c[0],'price':c[1]} for k,c in enumerate(ch)]}
ESP=[('pacoca','Paçoca','Batido com leite e paçoca, recheado com creme de paçoca, leite em pó e farofa de paçoca.'),('morango','Morango','Batido com morango e leite, recheado com creme de morango e leite em pó.'),('maracuja','Maracujá','Batido com maracujá e leite, recheado com creme de maracujá e leite em pó.'),('tradicional','Tradicional','Batido com banana e leite, recheado com leite condensado e leite em pó.')]
PRE=[('morango-nutella','Morango com Nutella','Batido com morango e leite, recheado com creme de morango, leite em pó e Nutella.'),('oreo','Oreo','Batido com leite e Oreo, recheado com creme de Oreo, leite em pó e farofa de Oreo.'),('ninho-nutella','Ninho com Nutella','Batido com leite em pó, recheado com creme de Ninho, leite em pó e Nutella.')]
def sab(i,n,lst):return _g('%s%d'%(i,n),'Garrafinha %d: escolha o sabor'%n,1,1,[(x,0) for x in lst])
NE=[x[1] for x in ESP];NP=[x[1] for x in PRE]
def salg(n):return _g('sg%d'%n,'Salgados (%d)'%n,1,1,[('Coxinhas',0),('Risole misto',0),('Enroladinho de salsicha',0),('Empada de carne de sol (+R$ 0,50 cada)',round(0.5*n,2)),('Variados: escreva no campo de observações',0)])
PROD=[dict(k=k,n=n+' · 300 ml',p=14.99,c='Especiais · 300 ml',d=d+' Garrafinha de 300 ml.',o=[],av=True) for k,n,d in ESP]
PROD+=[dict(k=k,n=n+' · 300 ml',p=16.99,c='Premium · 300 ml',d=d+' Garrafinha de 300 ml.',o=[],av=True) for k,n,d in PRE]
PROD+=[dict(k='promo2',n='2 Especiais',p=28.0,c='Promoções',d='Duas garrafinhas de 300 ml dos sabores Especiais (Paçoca, Morango, Maracujá ou Tradicional).',o=[sab('pa',i,NE) for i in (1,2)],av=True),
 dict(k='promo3',n='3 Especiais',p=40.0,c='Promoções',d='Três garrafinhas de 300 ml dos sabores Especiais.',o=[sab('pb',i,NE) for i in (1,2,3)],av=True),
 dict(k='promo4',n='4 Especiais',p=55.0,c='Promoções',d='Quatro garrafinhas de 300 ml dos sabores Especiais.',o=[sab('pc',i,NE) for i in (1,2,3,4)],av=True),
 dict(k='promo2p',n='2 Premium',p=32.0,c='Promoções',d='Duas garrafinhas de 300 ml dos sabores Premium (Morango com Nutella, Oreo ou Ninho com Nutella).',o=[sab('pd',i,NP) for i in (1,2)],av=True)]
for n,(qt,pr) in enumerate([(1,22.0),(2,40.0),(3,58.0),(4,80.0)],1):
    PROD.append(dict(k='combo%d'%n,n='Combo %d · %d garrafinha%s + %d salgados'%(n,qt,'s' if qt>1 else '',2*qt),p=pr,c='Combos Gordinhas',d='Doce + salgado, combinação perfeita! %d garrafinha%s de 300 ml (sabores Especiais) e %d salgados: coxinha, risole misto, enroladinho de salsicha ou empada de carne de sol (+R$ 0,50 em cada).'%(qt,'s' if qt>1 else '',2*qt),o=[sab('cb%d'%n,i,NE) for i in range(1,qt+1)]+[salg(2*qt)],av=True))
def _quadrado(c):
    import numpy as np
    from PIL import ImageFilter as _IF
    w,h=c.size;T=max(w,h);arr=np.array(c);px=(T-w)//2;py=(T-h)//2
    pad=np.pad(arr,((py,T-h-py),(px,T-w-px),(0,0)),mode='edge');bl=np.array(Image.fromarray(pad).filter(_IF.GaussianBlur(max(10,T//20)))).astype(float)
    m=np.ones((T,T));m[py:py+h,px:px+w]=0;m=np.array(Image.fromarray((m*255).astype(np.uint8)).filter(_IF.GaussianBlur(8))).astype(float)/255;m[py+10:py+h-10,px+10:px+w-10]=0
    return Image.fromarray((pad*(1-m[...,None])+bl*m[...,None]).astype(np.uint8))
def foto(chave,f):
    # recortes das fotos da arte do cardápio/combos do dono: foto inteira centralizada no card 9:16, fundo desfocado da própria foto
    import os
    from PIL import ImageFilter as _IF
    src=H+'/fontes/t_%s.png'%chave
    if not os.path.exists(src):return 'fotos/p_logo.jpg'
    t=Image.open(src).convert('RGB');W,Hh=540,960
    import numpy as _np
    # garrafinhas (tile estreito): janela 9:16 recortada da própria foto (sem faixas nas laterais), enquadrada pela tampa
    if chave.startswith(('promo','combo')):
        # fotos largas (garrafinhas lado a lado): proporção natural, sem preencher cima/baixo; o card desses itens usa a mesma proporção
        tw,th=t.size;tgt=1.06;nw=tw;nh=int(tw/tgt)
        if nh>th:nh=th;nw=int(th*tgt)
        x0=(tw-nw)//2;y0=(th-nh)//2;c=t.crop((x0,y0,x0+nw,y0+nh)).resize((1060,1000),Image.LANCZOS)
        n_='p_%s-v5.jpg'%chave;save(n_,c.filter(_IF.UnsharpMask(radius=1.5,percent=50,threshold=2)),92);return 'fotos/'+n_
    _fit=(t.width/t.height<W/Hh) and (t.height>=t.width*Hh/W) and not chave.startswith(('promo','combo'))
    if _fit:
        a0=_np.array(t).astype(int);hw=int(t.width*Hh/W)
        dk=(a0.max(axis=2)<45);cols=slice(int(t.width*.25),int(t.width*.75));rr=_np.where(dk[:,cols].sum(axis=1)>int(t.width*.18))[0]
        cap=int(rr[0]) if len(rr) else int(t.height*.2);y0=max(0,min(t.height-hw,cap-int(hw*.09)))
        c=t.crop((0,y0,t.width,y0+hw)).resize((W,Hh),Image.LANCZOS);bg=c;px=py=0
        n_='p_%s-v5.jpg'%chave;save(n_,bg.filter(_IF.UnsharpMask(radius=1.5,percent=60,threshold=2)),92);return 'fotos/'+n_
    # foto inteira no card 9:16, sem faixas: o fundo é montado com a cor da parede da própria foto (média das bordas, linha a linha) e a foto entra com degradê largo
    if t.width/t.height>W/Hh:
        w2=W;h2=int(t.height*W/t.width);fg=t.resize((w2,h2),Image.LANCZOS);px=0;py=(Hh-h2)//2;a_=_np.array(fg).astype(float)
        top=a_[:6].mean(axis=(0,));bot=a_[-6:].mean(axis=(0,))
        bgc=_np.zeros((Hh,W,3));
        for y in range(Hh):
            if y<py:bgc[y]=top
            elif y>=py+h2:bgc[y]=bot
            else:bgc[y]=a_[y-py]
        bgc[:py]=top;bgc[py+h2:]=bot
        bg=Image.fromarray(bgc.astype(_np.uint8)).filter(_IF.GaussianBlur(40))
        m=Image.new('L',(w2,h2),255);md=ImageDraw.Draw(m);f=90
        for i in range(f):
            v=int(255*i/f)
            if py>0:md.line((0,i,w2,i),fill=v);md.line((0,h2-1-i,w2,h2-1-i),fill=v)
    else:
        h2=Hh;w2=int(t.width*Hh/t.height);fg=t.resize((w2,h2),Image.LANCZOS);px=(W-w2)//2;py=0;a_=_np.array(fg).astype(float)
        edge=(a_[:,:8].mean(axis=1)+a_[:,-8:].mean(axis=1))/2
        edge=_np.array(Image.fromarray(edge.reshape(Hh,1,3).astype(_np.uint8)).filter(_IF.GaussianBlur(30))).astype(float)
        bg=Image.fromarray(_np.repeat(edge,W,axis=1).astype(_np.uint8))
        m=Image.new('L',(w2,h2),255);md=ImageDraw.Draw(m);f=min(90,w2//4)
        for i in range(f):
            v=int(255*i/f);md.line((i,0,i,h2),fill=v);md.line((w2-1-i,0,w2-1-i,h2),fill=v)
    bg.paste(fg,(px,py),m)
    n_='p_%s-v3.jpg'%chave;save(n_,bg,92);return 'fotos/'+n_
P=[]
for x in PROD:
    P.append(dict(id=uid(x['n']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=x['av']))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='garrafinhas de açaí de 300 ml: especiais (R$ 14,99), premium (R$ 16,99), promoções e combos com salgados. Mangabeira, João Pessoa - PB. Delivery rápido. Peça pelo site.'
HORA='Seg a sáb 14h–23h · Dom 11h–23h'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Açaí cremoso artesanal!'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Açaí cremoso artesanal em garrafinhas de 300 ml, promoções e combos com salgados. Delivery rápido. Peça pelo site.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Garrafinhas de açaí cremoso</h2>'),
      ('<span>Loja delivery</span>','<span>João Pessoa - PB</span>'),('Loja delivery','João Pessoa - PB'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo-v2.jpg'),
      ('1 garrafa de 500 ml grátis','1 garrafa grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>O Açaí das Gordinhas JP faz açaí cremoso artesanal em garrafinhas de 300 ml, batido com leite e recheado com cremes: sabores Especiais (R$ 14,99), Premium com Nutella e Oreo (R$ 16,99), promoções de 2, 3 ou 4 garrafinhas e combos com salgados (coxinha, risole misto, enroladinho e empada de carne de sol). Atendemos de segunda a sábado, das 14h às 23h, e aos domingos, das 11h às 23h, em Mangabeira/Valentina, com delivery rápido. Peça pelo site!</p>',s)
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
s=prefixo(textos(s));s=s.replace('agj-v6','agj-v6');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)
s=s.replace('2048/1152','2016/1056').replace('</style></head>','/*fotos-largas*/.bt-card[data-cat="cat-promoc-es"] .bt-card-img img,.bt-card[data-cat="cat-combos-gordinhas"] .bt-card-img img{aspect-ratio:1060/1000!important}/*foto-vertical*/.bt-card-img img{aspect-ratio:9/16!important}.pm-media{aspect-ratio:auto!important;height:min(48vh,420px)}.pm-media img{width:100%;height:100%;object-fit:contain!important;background:#22073a}</style></head>',1)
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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('agj-v69','agj-v6').replace('agj-v69','agj-v6').replace('agj-v69','agj-v6').replace('agj-v6','agj-v6');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-agj-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Açaí das Gordinhas JP (João Pessoa-PB): garrafinhas 300 ml, promoções e combos. Pode rodar mais de uma vez.\nupdate public.agj_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'acaidasgordinhasjp','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
