import re,itertools
L='../logo/'
rd=lambda n:open(L+n,encoding='utf8').read()
t=open('book.template.html',encoding='utf8').read()
src={'NEG':rd('dynamis-logo-negativo.svg'),'POS':rd('dynamis-logo-positivo.svg'),'MB':rd('dynamis-logo-mono-branco.svg'),'MP':rd('dynamis-logo-mono-preto.svg'),'SYM':rd('dynamis-simbolo-negativo.svg')}
out=src['NEG'].replace('fill="#FFFFFF"','fill="none" stroke="#FFFFFF" stroke-width="14"')
src['OUT']=out
c=itertools.count()
def rep(m):
    s=src[m.group(1)]; n=next(c)
    return s.replace('id="g"',f'id="g{n}"').replace('url(#g)',f'url(#g{n})')
t=re.sub(r'\{\{(\w+)\}\}',rep,t)
open('book.html','w',encoding='utf8').write(t)
