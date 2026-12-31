"""Generador local de planos de cortes STEP en mm. Ejecutar con Python de FreeCAD."""
import FreeCAD as App, Part
import argparse, json, math, hashlib
from html import escape
from pathlib import Path

def num(n):
    return f'{n:.3f}'.rstrip('0').rstrip('.').replace('.', ',')

def generate(src, config, dest):
    if src.suffix.lower() not in ('.step','.stp') or dest.suffix.lower() != '.html':
        raise ValueError('Se requiere STEP de entrada y HTML de salida')
    shape = Part.read(str(src.resolve()))
    if not shape.Solids or not shape.isValid():
        raise ValueError('Revisar sólido STEP')
    cfg=json.loads(config.read_text(encoding='utf-8-sig'))
    cards=[]
    groups={}
    for view in cfg['views']:
        axis=view['axis']
        i='XYZ'.index(axis)
        u,v=[k for k in range(3) if k!=i]
        planes=shape.slice(App.Vector(*[int(k==i) for k in range(3)]),float(view['at']))
        if not planes or not all(w.isClosed() for w in planes):
            raise ValueError('Corte vacío o abierto en '+view['title'])
        pts=[p.Point for w in planes for p in w.Vertexes]
        x0,x1=min(p[u] for p in pts),max(p[u] for p in pts)
        y0,y1=min(p[v] for p in pts),max(p[v] for p in pts)
        for w in planes:
            bb=w.BoundBox
            a,c=['XYZ'[k] for k in (u,v)]
            x0=min(x0,getattr(bb,a+'Min'));x1=max(x1,getattr(bb,a+'Max'))
            y0=min(y0,getattr(bb,c+'Min'));y1=max(y1,getattr(bb,c+'Max'))
        scale=min(760/(x1-x0),420/(y1-y0))
        X=lambda x:500+(x-(x0+x1)/2)*scale
        Y=lambda y:290-(y-(y0+y1)/2)*scale
        path=''
        circles=[]
        for w in planes:
            poly=w.discretize(Deflection=0.02)
            path+='M'+' '.join(f'{X(p[u]):.2f},{Y(p[v]):.2f}' for p in poly)+'Z'
            if len(w.Edges)==1 and isinstance(w.Edges[0].Curve,Part.Circle):
                curve=w.Edges[0].Curve
                circles.append((curve.Location[u],curve.Location[v],curve.Radius))
        svg=f'<path d="{path}" fill-rule="evenodd" fill="#d9e7ed" stroke="#22394d" stroke-width="1.8"/>'
        def layer(name,body):
            k=groups.setdefault(name,len(groups))
            return f'<g class="d g{k}" color="{"#116856 #0067a3 #ae440a #754099".split()[k%4]}">{body}</g>'
        def dim(horizontal,start,stop,edge,offset,name):
            a,b=sorted((X(start),X(stop)) if horizontal else (Y(start),Y(stop)))
            base=Y(edge) if horizontal else X(edge)
            z=base+offset
            mid=(a+b)/2 if b-a>22 else b+17
            transform='' if horizontal else 'transform="matrix(0 1 1 0 0 0)"'
            label=num(abs(stop-start))
            tx,ty=(mid,z-9) if horizontal else (z-10,mid)
            rot='' if horizontal else f'transform="rotate(-90 {tx} {ty})"'
            return layer(name,f'<path {transform} d="M{a} {base}V{z}H{b}V{base}M{a-5} {z+5}l10 -10M{b-5} {z+5}l10 -10" fill="none" stroke="currentColor"/><text {rot} x="{tx}" y="{ty}">{label}</text>')
        svg+=dim(True,x0,x1,y1,-45,'Generales')+dim(False,y0,y1,x0,-54,'Generales')
        for h,start,stop,edge,off,name in view.get('dims',[]):
            if h not in ['H','V'] or start==stop:raise ValueError('Cota inválida')
            for val in [start,stop]:
                if not any(abs(p[u if h=='H' else v]-val)<.001 for p in pts):
                    raise ValueError(f'Cota sin vértice de referencia: {val}')
            svg+=dim(h=='H',start,stop,edge,off,name)
        for x,y,r in circles:
            svg+=layer('Perforaciones',f'<text x="{X(x)}" y="{Y(y)+5}">Ø{num(2*r)}</text>')
        if len(circles)>1 and len({round(y,4) for x,y,r in circles})==1:
            c=sorted(circles)
            svg+=dim(True,c[0][0],c[1][0],c[0][1],Y(y1)-14-Y(c[0][1]),'Perforaciones')
        cards.append(f'<section><h2>{escape(view["title"])} · {axis} = {num(view["at"])} mm</h2><svg viewBox="0 0 1000 580">{svg}</svg></section>')
    if not cards:raise ValueError('Faltan vistas')
    buttons=''.join(f'<label><input checked type="checkbox" value="g{i}">{escape(k)}</label>' for k,i in groups.items())
    title=escape(cfg['title'])
    digest=hashlib.sha256(src.read_bytes()).hexdigest()[:12]
    dest.write_text(f"""<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{title}</title>
<style>body{{font:16px system-ui;color:#18364a;background:#edf3f6;max-width:1050px;margin:auto;padding:16px}}nav,section{{background:white;padding:16px;margin:12px auto;border-radius:12px}}nav{{position:sticky;top:0;display:flex;align-items:center;gap:14px;flex-wrap:wrap}}button{{padding:9px}}h2{{font-size:18px}}svg{{width:100%}}text{{font:bold 17px Arial;text-anchor:middle;fill:currentColor;stroke:white;stroke-width:4;paint-order:stroke}}.off{{display:none}}@media print{{nav{{display:none}}section{{break-inside:avoid}}svg{{max-height:70vh}}}}</style>
<h1>{title}</h1>Medidas en mm · Cortes sin escala de impresión · {escape(src.name)} · SHA-256 {digest}…
<nav><button id="all">Ocultar cotas</button>{buttons}<button onclick="window.print()">Imprimir / PDF</button></nav>{''.join(cards)}
<script>const boxes=Array.from(document.querySelectorAll('input')),btn=document.getElementById('all');
function sync(){{for(let b of boxes)document.querySelectorAll('.'+b.value).forEach(g=>g.classList.toggle('off',!b.checked));btn.textContent=boxes.some(b=>b.checked)?'Ocultar cotas':'Mostrar cotas'}}
boxes.forEach(b=>b.onchange=sync);btn.onclick=()=>{{let on=!boxes.some(b=>b.checked);boxes.forEach(b=>b.checked=on);sync()}};sync()</script></html>""",encoding='utf8')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for key in ('step','views','html'):ap.add_argument(key,type=Path)
    args=ap.parse_args()
    generate(args.step,args.views,args.html)

