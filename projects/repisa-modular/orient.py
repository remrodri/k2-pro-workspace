import FreeCAD as A,Part,Mesh
s=Part.read('outputs/probeta-recto.step')
s.rotate(A.Vector(),A.Vector(1,0,0),-90)
s.translate(A.Vector(0,0,32))
s.exportStl('outputs/probeta-riel-vertical.stl')
m=Mesh.Mesh('outputs/probeta-riel-vertical.stl')
print(m.isSolid(),m.BoundBox,m.Volume)
assert m.isSolid() and abs(m.Volume-13042)<0.1
