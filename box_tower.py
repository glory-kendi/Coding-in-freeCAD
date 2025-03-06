import FreeCAD as App
import Part
from FreeCAD import Base , Gui
doc = App.newDocument("box_tower")
num_boxes = 5 
start_size = 50
for i in range (num_boxes):
	size = start_size - (i*8)
	height = 10
	box = Part.makeBox(size,size,height)
	z_position = i*height
	box.translate(Base.Vector(0,0,z_position))
	box_obj = doc.addObject("Part::Feature",f"Box - {i+1}")
	box_obj.Shape = box
doc.recompute()
Gui.SendMsgToActiveView("ViewFit")	