import re,itertools
L='../../logo/'; rd=lambda n:open(L+n,encoding='utf8').read()
t=open('posts.template.html',encoding='utf8').read()
sym=rd('dynamis-simbolo-negativo.svg').replace('stop-color="#4DA3FF"','stop-color="#fff"').replace('stop-color="#007AFF"','stop-color="#fff"')
src={'POS':rd('dynamis-logo-positivo.svg'),'NEG':rd('dynamis-logo-negativo.svg'),'MB':rd('dynamis-logo-mono-branco.svg'),'SYMW':sym}
c=itertools.count()
def rep(m):
    n=next(c); return src[m.group(1)].replace('id="g"',f'id="g{n}"').replace('url(#g)',f'url(#g{n})')
open('posts.html','w',encoding='utf8').write(re.sub(r'\{\{(\w+)\}\}',rep,t))
