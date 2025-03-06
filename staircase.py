import FreeCAD as App
import Part
import math as m
from FreeCAD import Base,Gui
doc = App.newDocument("Staircase")
num_steps = 12
step_angle = 30
radius = 40
step_height = 10
step_size = 30
for i in range (num_steps):
	angle = i*step_angle
	x = radius * m.cos(m.radians(angle))
	y = radius * m .sin(m.radians(angle))
	z = i*step_height
	step = Part.makeBox(step_size,step_size/3,step_height/2)
	step.rotate(Base.Vector(0,0,0),Base.Vector(0,0,1),angle)
	step.translate(Base.Vector(x,y,z))
	step_obj = doc.addObject("Part::Feature",f"step - {i+1}")
	step_obj.Shape = step
	color_value = i/num_steps
	step_obj.ViewObject.ShapeColor = (0.3,0.5,color_value)
doc.recompute()
Gui.SendMsgToActiveView("ViewFit")	
	