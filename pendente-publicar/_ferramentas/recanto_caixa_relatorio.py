# Adiciona as abas "Caixa" e "Relatório" ao painel do Recanto do Lanche (painel.html do cardápio e index.html do painelrecanto).
# Reaproveita os módulos dos outros painéis (acaidotubarao). Idempotente. Atualiza o manifest.json de cada projeto.
import os,re,json,hashlib
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/..')+'/'
SRC=open(R+'acaidotubarao/alterados/.vercel/output/static/painel.html',encoding='utf8').read()
def modulo(marca,fim='</script>'):
    i=SRC.index(marca);a=SRC.rfind('<script',0,i);b=SRC.index(fim,i)+len(fim);return SRC[a:b]
CAIXA=modulo('/*adm-caixa*/')
REL=modulo('/*adm-rel*/')
ALVOS=[('cardapiorecantodolanche','.vercel/output/static/painel.html'),('painelrecanto','index.html')]
def patch(s):
    if 'data-caixa-root' in s:return None,'já tem'
    m=re.search(r'var SU="([^"]+)",SK="([^"]+)"',s) or re.search(r'SU="([^"]+)",SK="([^"]+)"',s)
    if not m:return None,'sem URL/chave do banco'
    su,sk=m.group(1),m.group(2)
    def rep(a,b):
        nonlocal s
        if s.count(a)!=1:raise SystemExit('âncora não encontrada uma vez: '+a[:70]+' (%d)'%s.count(a))
        s=s.replace(a,b)
    rep('["dash","Painel",r.dash],','["dash","Painel",r.dash],["rel","Relatório",r.dash],["caixa","Caixa",r.receipt],')
    rep("""A==="fiado"?'<section class="adm-v" data-fiado-root></section>':""","""A==="fiado"?'<section class="adm-v" data-fiado-root></section>':A==="caixa"?'<section class="adm-v" data-caixa-root></section>':A==="rel"?'<section class="adm-v" data-rel-root></section>':""")
    rep('A==="fiado"&&window.admFiado&&window.admFiado.mount(oe("[data-fiado-root]"),p,L);','A==="fiado"&&window.admFiado&&window.admFiado.mount(oe("[data-fiado-root]"),p,L);A==="caixa"&&window.admCaixa&&window.admCaixa.mount(oe("[data-caixa-root]"),p,L);A==="rel"&&window.admRel&&window.admRel.mount(oe("[data-rel-root]"));')
    caixa_api='''async caixaList(){const x=await t.from("site_inbox").select("id,data,status,created_at").eq("kind","contato").eq("data->>tipo","caixa").order("created_at",{ascending:!1}).limit(60);if(x.error)throw x.error;return x.data||[]},async caixaReabrir(o){const x=await t.from("site_inbox").update({status:"cancelado"}).eq("id",o).select("id");if(x.error||!x.data||!x.data.length)throw new Error("caixa")},async caixaSave(o){const x=await t.from("site_inbox").insert({kind:"contato",data:o});if(x.error)throw x.error;try{await t.from("site_inbox").update({status:"concluido"}).eq("kind","contato").eq("data->>tipo","caixa").eq("status","novo")}catch(e){}},'''
    rep('async fiadoList(){',caixa_api+'async fiadoList(){')
    rel=REL.replace('IN="tub_inbox"','IN="site_inbox"')
    rel=re.sub(r'var SU="[^"]+",SK="[^"]+"','var SU="%s",SK="%s"'%(su,sk),rel,count=1)
    assert 'site_inbox' in rel and su in rel
    j=s.rfind('</script>')+len('</script>');ins='<style>.adm-tabbar{grid-auto-columns:minmax(66px,1fr)!important;overflow-x:auto;scrollbar-width:none}.adm-tabbar::-webkit-scrollbar{display:none}.adm-tabbar .adm-nav{overflow:visible!important}</style>'+CAIXA+rel  # depois do último script (a palavra </body> aparece dentro de textos de script)
    s=s[:j]+ins+s[j:]
    return s,'ok'
for proj,rel in ALVOS:
    p=R+proj+'/alterados/'+rel;s=open(p,encoding='utf8').read();n,msg=patch(s)
    if n is None:print(proj,msg);continue
    open(p,'w',encoding='utf8').write(n);b=n.encode('utf8');mf=R+proj+'/manifest.json';m=json.load(open(mf))
    e=[x for x in m['files'] if x['file']==rel][0];e['sha']=hashlib.sha1(b).hexdigest();e['size']=len(b);json.dump(m,open(mf,'w'),indent=1);print(proj,msg)
