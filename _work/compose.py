import json,os,sys
root=sys.argv[1]; w=json.load(open(os.path.join(root,'_work','wordmark.json')))
# symbol in original px coords: bbox x447-848,y392-843 ; height 451 -> scale to cap height 686
S=686/451.0
sym_w=401*S
gap=70   # font units between symbol and 'y'
def symbol(grad_id='g', white='#FFFFFF', blue=True, flat=None):
    fill_blob = flat if flat else f'url(#{grad_id})'
    return f'''<g transform="translate({-447*S:.2f},{-843*S:.2f}) scale({S:.4f})">
<path d="M479 423.5H622.5A194 194 0 0 1 622.5 811.5H479" fill="none" stroke="{white}" stroke-width="63" stroke-linecap="round"/>
<circle cx="488" cy="545" r="41" fill="{fill_blob}"/>
<path d="M484 647H520C555 647 575 625 588 598C600 570 625 543 657 543C700 543 728 580 728 622C728 680 685 719 625 719H484A36 36 0 0 1 484 647Z" fill="{fill_blob}"/>
</g>'''
def logo(text='#FFFFFF', accent='url(#g)', flat=None, sym_white=None, bg=None, pad=260):
    sym_white = sym_white or text
    tx = sym_w+gap
    ix,iy = w['idot']
    width = tx+w['adv']
    # i dot: circle sitting above stem, same size as symbol dot ratio
    r=78; cx=tx+ix; cy=-w['xh']-130
    acc = flat if flat else accent
    W=width+2*pad; H=686+260+2*pad  # includes descender room
    body=f'''<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4DA3FF"/><stop offset="1" stop-color="#007AFF"/></linearGradient></defs>
{f'<rect x="{-pad}" y="{-686-pad}" width="{W:.0f}" height="{H:.0f}" fill="{bg}"/>' if bg else ''}
{symbol('g',sym_white,True,flat)}
<g transform="translate({tx:.1f},0)"><path d="{w['d']}" fill="{text}"/></g>
<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{acc}"/>'''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-686-pad} {W:.0f} {H:.0f}">{body}</svg>'
out=os.path.join(root,'logo')
open(out+'/dynamis-logo-negativo.svg','w').write(logo('#FFFFFF',pad=60))
open(out+'/dynamis-logo-positivo.svg','w').write(logo('#0F1526',pad=60))
open(out+'/dynamis-logo-mono-branco.svg','w').write(logo('#FFFFFF',flat='#FFFFFF',pad=60))
open(out+'/dynamis-logo-mono-preto.svg','w').write(logo('#0F1526',flat='#0F1526',pad=60))
# simbolo
def sym_only(bg=None,white='#fff',flat=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-40 -{686+40} {sym_w+80:.0f} {686+80}"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4DA3FF"/><stop offset="1" stop-color="#007AFF"/></linearGradient></defs>{symbol("g",white,True,flat)}</svg>'
open(out+'/dynamis-simbolo-negativo.svg','w').write(sym_only())
open(out+'/dynamis-simbolo-positivo.svg','w').write(sym_only(white='#0F1526'))
# prancha
def inline(svgtxt): return svgtxt
def card(bg,svg,fg): return f'<div class="c" style="background:{bg};color:{fg}">{svg}</div>'
neg=logo('#FFFFFF',pad=60); pos=logo('#0F1526',pad=60)
mb=logo('#FFFFFF',flat='#FFFFFF',pad=60); mp=logo('#0F1526',flat='#0F1526',pad=60)
def uid(s,n): return s.replace('id="g"',f'id="g{n}"').replace('url(#g)',f'url(#g{n})')
sn=sym_only(); sp=sym_only(white='#0F1526')
html=f'''<!doctype html><meta charset="utf-8"><style>
body{{margin:0;background:#0A0E1A;font-family:Arial;width:1800px}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:24px;padding:24px}}
.c{{height:340px;display:flex;align-items:center;justify-content:center;border-radius:6px}}
.c svg{{width:70%}} .c.s svg{{width:auto;height:60%}}
</style><div class="g">
<div class="c" style="background:#0F1526">{uid(neg,1)}</div>
<div class="c" style="background:#FFFFFF">{uid(pos,2)}</div>
<div class="c" style="background:#007AFF">{uid(mb,3)}</div>
<div class="c" style="background:#E4E8F0">{uid(mp,4)}</div>
<div class="c s" style="background:#0F1526">{uid(sn,5)}</div>
<div class="c s" style="background:#FFFFFF">{uid(sp,6)}</div>
</div>'''
open(os.path.join(root,'_work','prancha.html'),'w').write(html)
