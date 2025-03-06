import FreeCAD as App
import Part
import math as m
from FreeCAD import Base, Gui
import time
doc = App.newDocument("wave_machine")
grid_size = 15
spacing = 8
sphere_radius = 1.5
spheres = []
for x in range (grid_size):
	row = []
	for y in range (grid_size):
		sphere = Part.makeSphere(sphere_radius)
		sphere.translate(Base.Vector(x*spacing,y*spacing,0))
		sphere_obj = doc.addObject("Part::Feature",f"Sphere_{x}_{y}")
		sphere_obj.Shape = sphere
		color_x = x/grid_size
		color_y = y/grid_size
		sphere_obj.ViewObject.ShapeColor = (color_x,0.5,color_y)
		row.append(sphere_obj)
	spheres.append(row)
doc.recompute()
Gui.SendMsgToActiveView("ViewFit")

wave_speed =5
frames=120
for frame in range(frames):
	time_offset=frame*0.1
	for x in range(grid_size):
		for y in range(grid_size):
			sphere=spheres[x][y]
			dist=m.sqrt(x**2+y**2)
			height=5*m.sin(dist/3-time_offset)*m.esp(-dist/10)
			height+=3*m.sin(m.sqrt((x-7)**2+(y-7)**2)/2-time_offset)
			sphere.Placement.Base.z=height
	doc.recompute()
	t.sleep(0.05)				