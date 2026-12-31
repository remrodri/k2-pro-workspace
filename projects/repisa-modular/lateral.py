"""Ejecutar con Python de FreeCAD. Medidas en mm. Frente en X=0, base Z=0."""
import FreeCAD as App, Part, Mesh, MeshPart
V=App.Vector
from pathlib import Path
out=Path(__file__).resolve().parent/'outputs'
out.mkdir(exist_ok=True)
L,H,T=200.,100.,20.
D,margin,depth=21.5,3.,17.
radius=D/2+margin
pitch=(L-2*radius)/5
stop,step,first=3.,11.,37.5
mouth,inside,lip,groove=3.,6.,1.5,5.
assert first-mouth/2>radius+D/2 and first+5*step-mouth/2+inside<=H-3
doc=App.newDocument('Lateral')
body=Part.makeBox(L,T,H)
body=body.makeFillet(radius,[e for e in body.Edges if e.BoundBox.YLength>T-.01 and e.CenterOfMass.z>H-.01])
def stage(name,shape):
    assert shape.isValid() and len(shape.Solids)==1
    obj=doc.addObject('Part::Feature',name)
    obj.Shape=shape
    obj.Visibility=False
    return obj
stage('Panel',body)
for i in range(6):
    body=body.cut(Part.makeCylinder(D/2,depth+1,V(radius+i*pitch,-1,H-radius),V(0,1,0)))
stage('Alojamientos',body)
for i in range(6):
    z=H-first-i*step+mouth/2
    for back in (False,True):
        pts=[(-1,0),(groove,0),(groove,inside),(lip,inside),(lip,mouth),(-1,mouth),(-1,0)]
        wire=Part.makePolygon([V(stop,T-y if back else y,z-h) for y,h in pts])
        body=body.cut(Part.Face(wire).extrude(V(L-stop+1,0,0)))
body=body.removeSplitter()
obj=stage('LateralCompleto',body)
obj.Visibility=True
doc.recompute()
doc.saveAs(str(out/'lateral.FCStd'))
body.exportStep(str(out/'lateral.step'))
check=Part.read(str(out/'lateral.step'))
assert check.isValid() and len(check.Solids)==1 and abs(check.Volume-body.Volume)<.01
mesh=MeshPart.meshFromShape(Shape=body,LinearDeflection=.025,AngularDeflection=.12,Relative=False)
mesh.write(str(out/'lateral.stl'))
m=Mesh.Mesh(str(out/'lateral.stl'))
print(m.BoundBox,m.isSolid(),m.countComponents(),body.Volume,m.Volume)
assert m.isSolid() and m.countComponents()==1 and abs(m.Volume-body.Volume)<body.Volume*.001
for i in range(6):
    x=radius+i*pitch
    assert not body.isInside(V(x,16,H-radius),.001,False) and body.isInside(V(x,18,H-radius),.001,False)
    for y in [2,18]:
        z=H-first-i*step
        assert body.isInside(V(1,y,z),.001,False) and not body.isInside(V(199,y,z),.001,False)
App.closeDocument(doc.Name)
d=App.openDocument(str(out/'lateral.FCStd'))
print([(o.Name,o.Visibility) for o in d.Objects])


