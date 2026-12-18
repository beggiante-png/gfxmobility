# Adiciona a aba "Relatório" (modelo: painel da Madre Pizzaria) aos painéis de delivery.
# Uso: python3 adicionar_relatorio.py            -> aplica em todos os sites compatíveis
# Idempotente: painéis que já têm a aba são pulados. Atualiza o manifest.json de cada site.
import os,re,json,hashlib,sys,base64,subprocess
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/..')+'/'
REL='.vercel/output/static/painel.html'
def find(site):
    for r,_,fs in os.walk(R+site+'/alterados'):
        if 'painel.html' in fs:return os.path.join(r,'painel.html')
mad=open(find('madrepizzaria'),encoding='utf8').read()
i=mad.index('window.admRel=');a=mad.rfind('<script',0,i);b=mad.index('</script>',i)+9
MOD=mad[a:b]
# o card de sabores (pizzas) só aparece quando existem pizzas nos pedidos
old="""h+='<div class="rl-g"><section class="rl-c"><h3>🍕 Sabores mais pedidos</h3><p class="rl-s">Conta cada sabor, inclusive nas pizzas divididas</p>'+bars(R.sab,null,10)+'</section>';"""
new="""h+='<div class="rl-g">'+(Object.keys(R.sab).length?'<section class="rl-c"><h3>🍕 Sabores mais pedidos</h3><p class="rl-s">Conta cada sabor, inclusive nas pizzas divididas</p>'+bars(R.sab,null,10)+'</section>':'');"""
assert old in MOD;MOD=MOD.replace(old,new)
MOD=MOD.replace('.rl-b{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr) auto;gap:8px;align-items:center;font-size:13px}.rl-l{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}','.rl-b{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr) auto;gap:8px;align-items:center;font-size:13px}.rl-l{white-space:normal;overflow-wrap:anywhere;line-height:1.25}')
def jeanne_live():
    def api(u):return json.loads(subprocess.run(['curl','-sS','https://api.vercel.com'+u],capture_output=True,text=True).stdout)
    p=api('/v9/projects/acai-da-jeanne');dpl=p['targets']['production']['id'];t=api('/v6/deployments/%s/files'%dpl)
    def walk(ns,pre=''):
        for n in ns:
            q=pre+'/'+n['name'] if pre else n['name']
            if n.get('type')=='directory':yield from walk(n.get('children') or [],q)
            else:yield q,n.get('uid')
    fs=dict(walk(t));k=[k for k in fs if k.endswith('painel.html')][0]
    return base64.b64decode(api('/v7/deployments/%s/files/%s'%(dpl,fs[k]))['data']).decode('utf8')
def patch(s,tabela):
    if 'data-rel-root' in s:return None,'já tem'
    t1='["dash","Painel",r.dash],'
    if s.count(t1)!=1:return None,'estrutura diferente (abas)'
    s=s.replace(t1,t1+'["rel","Relatório",r.dash],')
    rend="C==="; 
    if 'C==="caixa"?\'<section class="adm-v" data-caixa-root></section>\':' in s and 'C==="caixa"&&window.admCaixa&&window.admCaixa.mount(' in s:
        ra='C==="caixa"?\'<section class="adm-v" data-caixa-root></section>\':';ma='C==="caixa"&&window.admCaixa&&window.admCaixa.mount('
    elif s.count('C==="fid"?\'<section class="adm-v" data-fid-root>')==1 and s.count('C==="fid"&&window.admFid&&window.admFid.mount(')==1:
        ra='C==="fid"?\'<section class="adm-v" data-fid-root>';ma='C==="fid"&&window.admFid&&window.admFid.mount('
    else:return None,'estrutura diferente (renderização)'
    if s.count(ra)!=1 or s.count(ma)!=1:return None,'âncora duplicada'
    s=s.replace(ra,'C==="rel"?\'<section class="adm-v" data-rel-root></section>\':'+ra)
    s=s.replace(ma,'C==="rel"&&window.admRel&&window.admRel.mount(_("[data-rel-root]"),S);'+ma)
    mod=MOD.replace('IN="mdr_inbox"','IN="%s"'%tabela)
    j=s.rfind('</body>')
    s=s[:j]+mod+s[j:] if j>=0 else s+mod
    return s,'ok'
if __name__=='__main__':
    for site in sorted(os.listdir(R)):
        mf=R+site+'/manifest.json'
        if not os.path.isfile(mf) or site=='madrepizzaria':continue
        p=find(site);m=json.load(open(mf))
        if site=='acai-da-jeanne':
            s=jeanne_live();p=R+site+'/alterados/'+REL;os.makedirs(os.path.dirname(p),exist_ok=True)
        elif p:s=open(p,encoding='utf8').read()
        else:continue
        if not re.search(r'\["dash","Painel"',s):continue
        tb=sorted(set(re.findall(r'["\']([a-z0-9]+_inbox)["\']',s)))
        if len(tb)!=1:print(site,'PULADO: tabela de pedidos não identificada',tb);continue
        if 'hkqicvssabntmaoifyau' not in s:print(site,'PULADO: outro banco de dados');continue
        n,msg=patch(s,tb[0])
        if n is None:print(site,'PULADO:',msg);continue
        open(p,'w',encoding='utf8').write(n);b=n.encode('utf8')
        e=[f for f in m['files'] if f['file']==REL][0];e['sha']=hashlib.sha1(b).hexdigest();e['size']=len(b)
        json.dump(m,open(mf,'w'),indent=1);print(site,'ok',tb[0])
