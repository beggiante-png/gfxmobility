# Açaí na Garrafa: cardápio final de 7 itens (3 de R$ 20 primeiro, depois 4 de R$ 25). Edita o site e o painel já gerados (não roda o gerador).
import re,json,os,hashlib
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/..')+'/';S=R+'alterados/.vercel/output/static/'
ORDEM=['Açaí natural','Açaí com leite em pó','Açaí com leite condensado','Açaí com creme de Paçoca','Açaí com leite em pó e Nutella','Açaí com creme de Ovomaltine','Açaí com mousse de maracujá']
ORDEM=[n+' · 500 ml' for n in ORDEM]
dec=json.JSONDecoder()
# ---------- index.html
s=open(S+'index.html',encoding='utf8').read()
a=s.index('<div class="bt-grid">')+len('<div class="bt-grid">');b=s.index('</div><p class="empty"',a)
grade=s[a:b];arts=re.findall(r'<article class="bt-card rv".*?</article>',grade,re.S)
assert ''.join(arts)==grade,'grade com algo além dos cards'
por_nome={re.search(r'<h3>([^<]*)</h3>',x).group(1):x for x in arts}
novos=[por_nome[n] for n in ORDEM]
novos=[re.sub(r'--dl:[\d.]+s','--dl:%.2fs'%((i%6)*0.06),x,count=1) for i,x in enumerate(novos)]
s=s[:a]+''.join(novos)+s[b:]
ids_fora=[re.search(r'data-add="([^"]+)"',x).group(1) for n,x in por_nome.items() if n not in ORDEM]
m=re.search(r'(id="mvp-menu">)(.*?)(</script>)',s,re.S);menu=json.loads(m.group(2))
for i in ids_fora:menu['products'].pop(i,None)
menu['products']={k:menu['products'][k] for k in sorted(menu['products'],key=lambda k:ORDEM.index(menu['products'][k]['n']) if menu['products'][k]['n'] in ORDEM else 99)}
s=s[:m.start(2)]+json.dumps(menu,ensure_ascii=False)+s[m.end(2):]
for a_,b_ in [('com 10 sabores.','com 7 sabores.'),('São 10 sabores: do açaí natural (R$ 20) aos cremes de Nutella, Ovomaltine, Paçoca, KitKat, Morango e mousse de maracujá (R$ 25).','São 7 sabores: açaí natural, com leite em pó e com leite condensado (R$ 20), e os cremes de Paçoca, leite em pó com Nutella, Ovomaltine e mousse de maracujá (R$ 25).')]:
    if a_ in s:s=s.replace(a_,b_)
open(S+'index.html','w',encoding='utf8').write(s)
# ---------- painel.html: tira os 3 itens das listas e mapas
p=open(S+'painel.html',encoding='utf8').read()
def tira_obj(t,i):  # {"id": "<i>", ...} dentro de uma lista JSON
    while True:
        k=t.find('{"id": "%s"'%i)
        if k<0:return t
        _,e=dec.raw_decode(t[k:]);e+=k
        if t[e:e+2]==', ':e+=2
        elif t[k-2:k]==', ':k-=2
        t=t[:k]+t[e:]
def tira_par(t,i):  # "<i>": <valor> dentro de um mapa JSON
    while True:
        k=t.find('"%s": '%i)
        if k<0:return t
        _,e=dec.raw_decode(t[k+len(i)+4:]);e+=k+len(i)+4
        if t[e:e+2]==', ':e+=2
        elif t[k-2:k]==', ':k-=2
        t=t[:k]+t[e:]
for i in ids_fora:p=tira_par(tira_obj(p,i),i)
open(S+'painel.html','w',encoding='utf8').write(p)
# ---------- sw (renova cache) e manifest
w=open(S+'sw.js',encoding='utf8').read();v=int(re.search(r'var V="gar-v(\d+)"',w).group(1));w=w.replace('var V="gar-v%d"'%v,'var V="gar-v%d"'%(v+1));open(S+'sw.js','w',encoding='utf8').write(w)
m=json.load(open(R+'manifest.json'))
for e in m['files']:
    if e['file'] in ('.vercel/output/static/index.html','.vercel/output/static/painel.html','.vercel/output/static/sw.js'):
        b=open(S+e['file'].split('static/')[1],'rb').read();e['sha']=hashlib.sha1(b).hexdigest();e['size']=len(b)
json.dump(m,open(R+'manifest.json','w'),indent=1)
print('removidos:',len(ids_fora),'| ordem:',[re.search(r'<h3>([^<]*)</h3>',x).group(1)[:30] for x in novos])
