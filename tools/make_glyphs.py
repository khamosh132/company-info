import json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
SRC='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def run(text, wght, tracking=0):
    f=instantiateVariableFont(TTFont(SRC), {"wght":wght})
    gs=f.getGlyphSet(); cmap=f.getBestCmap(); hmtx=f['hmtx']
    x=0; parts=[]
    for ch in text:
        g=cmap[ord(ch)]
        parts.append((g,x)); x+=hmtx[g][0]+tracking
    adv=x-tracking
    # bounds
    bp=BoundsPen(gs)
    for g,ox in parts:
        tp=TransformPen(bp,(1,0,0,1,ox,0)); gs[g].draw(tp)
    return f,gs,parts,bp.bounds
def path(text,wght,tracking,cx,baseline,target_w=None,size=None):
    f,gs,parts,(xmin,ymin,xmax,ymax)=run(text,wght,tracking)
    s = target_w/(xmax-xmin) if target_w else size/f['head'].unitsPerEm
    w=(xmax-xmin)*s
    ox=cx-w/2 - xmin*s
    sp=SVGPathPen(gs)
    for g,gx in parts:
        tp=TransformPen(sp,(s,0,0,-s,ox+gx*s,baseline)); gs[g].draw(tp)
    return sp.getCommands(), (cx-w/2, baseline-ymax*s, cx+w/2, baseline-ymin*s)
uhk,ub=path("UHK",900,-10,256,300,target_w=386)
studios,sb=path("STUDIOS",700,380,256,410,size=34)
json.dump({"uhk":uhk,"ub":ub,"studios":studios,"sb":sb},open('paths.json','w'))
print(ub,sb)
