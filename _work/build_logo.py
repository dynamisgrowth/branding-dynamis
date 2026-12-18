import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

root = sys.argv[1]
f = TTFont(os.path.join(root,'fontes','Archivo-variable.ttf'))
f = instantiateVariableFont(f, {'wght':700,'wdth':100})
gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
print('upm',upm, 'xheight', getattr(f['OS/2'],'sxHeight',None))

def glyph(ch):
    return 'dotlessi' if ch=='ı' else cmap[ord(ch)]
text = 'ynam\u0131s'
track = -10
x = 0; paths=[]; idot=None
for ch in text:
    g = glyph(ch)
    pen = SVGPathPen(gs, ntos=lambda v: ('%.1f'%v).rstrip('0').rstrip('.'))
    tp = TransformPen(pen,(1,0,0,-1,x,0))   # flip Y
    gs[g].draw(tp)
    paths.append(pen.getCommands())
    if ch=='ı':
        bp=BoundsPen(gs); gs[g].draw(bp); b=bp.bounds
        idot=(x+(b[0]+b[2])/2, -b[3])   # top of stem
    x += gs[g].width + track
adv = x
xh = f['OS/2'].sxHeight; cap = f['OS/2'].sCapHeight
print('adv',adv,'xh',xh,'cap',cap,'idot',idot)
open(os.path.join(root,'_work','wordmark.json'),'w').write(
  __import__('json').dumps(dict(d=' '.join(paths),adv=adv,xh=xh,cap=cap,idot=idot,upm=upm)))
