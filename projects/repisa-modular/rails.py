import FreeCAD as App,Part
V=App.Vector
for mode in ['recto','45']:
 s=Part.makeBox(20,32,25)
 for top in [21,10]:
  for side in [0,1]:
   points=[(-1,0),(5,0),(5,6),(4.5 if mode=='45' else 1.5,6),(1.5,3),(-1,3),(-1,0)]
   v=[V(20-x if side else x,-1,top-y) for x,y in points]
   cut=Part.Face(Part.makePolygon(v)).extrude(V(0,30,0))
   s=s.cut(cut)
 assert s.isValid() and len(s.Solids)==1
 p='outputs/probeta-'+mode+'.step'
 s.exportStep(p)
 t=Part.read(p)
 print(mode,t.isValid(),len(t.Solids),t.Volume)
