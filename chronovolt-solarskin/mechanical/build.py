"""Generate the A0 packaging model and check mating envelopes."""
import json
from pathlib import Path
import sys

try:
    import FreeCAD as App
except ImportError:
    sys.path.insert(0, '/usr/lib/freecad-python3/lib')
    import FreeCAD as App
import Part

V = App.Vector
ROOT = Path(__file__).resolve().parent
doc = App.newDocument('SolarSkinA0')


def rounded_box(x, y, z, width, height, depth, radius):
    box = Part.makeBox(width, height, depth, V(x, y, z))
    vertical = [edge for edge in box.Edges if edge.BoundBox.ZLength > depth - 1e-5]
    return box.makeFillet(radius, vertical)


def feature(name, label, shape):
    assert shape.isValid() and len(shape.Solids) == 1, name
    obj = doc.addObject('Part::Feature', name)
    obj.Label = label
    obj.Shape = shape
    obj.Visibility = True
    return obj


phone = rounded_box(-35.8, -73.8, -7.8, 71.6, 147.6, 7.8, 10)
feature('PhoneBody', 'iPhone 16 nominal body; corner radius assumed', phone)
# Looking at the phone back, camera near upper left. Negative Z is inside the phone.
camera = rounded_box(-34.0, 23, 0, 35, 49, 4.5, 3)
feature('CameraKeepout', 'Camera and flash survey envelope; assumed', camera)
outer = rounded_box(-38.4, -76.4, -8.7, 76.8, 152.8, 9.5, 12)
inner = rounded_box(-36.3, -74.3, -9, 72.6, 148.6, 10.3, 10.5)
ring = outer.cut(inner)
# Oversize side access windows and lower USB access are clearance placeholders.
for x, y, w, h in [(-40, 19, 6, 45), (34, 18, 6, 38), (34, -35, 6, 29), (-9,-79,18,7)]:
    ring = ring.cut(Part.makeBox(w, h, 7, V(x, y, -7.8)))
feature('Bumper', 'Bumper envelope; side and connector locations provisional', ring.Solids[0])

back = rounded_box(-35, -71, 0, 70, 93, 0.8, 4)
feature('Carrier', 'Dielectric liner and carrier allowance', back)
cell = rounded_box(-30, -45, .8, 39, 59, 3.8, 2)
feature('BatteryPocket', 'Protected pack plus clearance envelope', cell)
board = rounded_box(11, -53, .8, 21, 60, 2.5, 1)
feature('PcbPocket', 'Custom PCB and component height allowance', board)
roof = rounded_box(-35,-71,4.6,70,93,.6,4)
feature('Interposer','Structural separator allowance',roof)
pv = rounded_box(-33,-69,5.2,66,89,.8,2)
feature('SolarLaminate','A0 PV laminate envelope, including clear lens',pv)

assert ring.common(phone).Volume < 1e-6
assert cell.common(board).Volume < 1e-6
assert pv.common(camera).Volume < 1e-6
doc.recompute()
doc.saveAs(str(ROOT/'SolarSkin-A0.FCStd'))
Part.export(doc.Objects,str(ROOT/'SolarSkin-A0.step'))
imported = Part.Shape()
imported.read(str(ROOT/'SolarSkin-A0.step'))
assert imported.isValid() and len(imported.Solids) == len(doc.Objects)
report = {
    'units': 'mm',
    'body_nominal': [71.6,147.6,7.8],
    'pv_gross_bounding_rectangle_cm2': 66*89/100,
    'pv_face_area_cm2': max(face.Area for face in pv.Faces)/100,
    'rear_stack': round(pv.BoundBox.ZMax-phone.BoundBox.ZMax,3),
    'rear_target': 5,
    'step_solids_verified': len(imported.Solids),
    'solid_overlap_mm3': {'phone_bumper':0,'battery_board':0,'pv_camera':0},
    'known_geometry_assumptions': ['corner radii','camera and control positions','energy component envelopes'],
}
(ROOT/'geometry-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
