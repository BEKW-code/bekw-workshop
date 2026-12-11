"""Draw the nominal rear plan and thickness stack at documented coordinates."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

fig = plt.figure(figsize=(11,8.5),facecolor='#f3f6f2')
fig.text(.065,.91,'CHRONOVOLT SOLARSKIN  /  A0',fontsize=25,weight='bold',color='#163737')
fig.text(.066,.865,'Base iPhone 16 · Packaging study · Millimeters',fontsize=11,color='#446160')
rear=fig.add_axes([.07,.14,.40,.67])
rear.set_aspect('equal')
rear.set(xlim=(-63,59),ylim=(-85,90))
rear.axis('off')


def footprint(x,y,w,h,r,fc,ec='white'):
    rear.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',
                                  fc=fc,ec=ec,lw=1.35))


footprint(-38.4,-76.4,76.8,152.8,12,'#263f43')
footprint(-35.8,-73.8,71.6,147.6,10,'#577577')
footprint(-34,23,35,49,3,'#d58850')
rear.text(-16,48,'CAMERA\nKEEPOUT',ha='center',va='center',fontsize=7,color='#182b2b')
footprint(-33,-69,66,89,2,'#163d47')
rear.add_patch(Rectangle((-30,-45),39,59,fill=False,linestyle='--',ec='#a6dbc8',lw=1.3))
rear.add_patch(Rectangle((11,-53),21,60,fill=False,linestyle='--',ec='#f4bd80',lw=1.3))
rear.text(-10,-18,'CELL\nPOCKET',ha='center',va='center',fontsize=8,color='#cff3e7')
rear.text(22,-24,'PCB\nBAY',ha='center',va='center',fontsize=8,color='#ffdaac')
rear.text(0,-60,'66 × 89 PV ENVELOPE',ha='center',va='center',fontsize=8,color='white')
rear.annotate('',(-35.8,81),(35.8,81),arrowprops=dict(arrowstyle='<->',color='#1e4243'))
rear.text(0,83,'71.6 PHONE BODY',ha='center',fontsize=8,color='#1e4243')
rear.annotate('',(-47,-73.8),(-47,73.8),arrowprops=dict(arrowstyle='<->',color='#1e4243'))
rear.text(-51,0,'147.6 PHONE BODY',rotation=90,va='center',ha='center',fontsize=8,color='#1e4243')
fig.text(.109,.13,'REAR PLAN · pockets shown under laminate',fontsize=9,weight='bold',color='#355752')

stack=fig.add_axes([.48,.35,.445,.43])
stack.set(xlim=(0,78),ylim=(-8.6,7.4))
stack.axis('off')
for z,h,color in [(-7.8,7.8,'#577577'),(0,.8,'#9fa9a4'),(4.6,.6,'#8ca6a1'),(5.2,.8,'#163d47')]:
    stack.add_patch(Rectangle((0,z),52,h,fc=color,ec='white'))
stack.add_patch(Rectangle((1,.8),33,3.8,fc='#7eb2a4',ec='white'))
stack.add_patch(Rectangle((35,.8),15,2.5,fc='#d58850',ec='white'))
stack.text(17,2.65,'3.8 cell pocket',ha='center',va='center',fontsize=9)
stack.text(42,2,'2.5 PCB',ha='center',va='center',fontsize=8)
stack.text(26,-3.9,'7.8 phone body',ha='center',va='center',fontsize=11,color='white')
stack.text(3,6.32,'0.8 laminate + 0.6 separator',fontsize=8)
stack.text(1,-8.48,'0.8 carrier at Z = 0',fontsize=8)
stack.annotate('',(58,0),(58,6),arrowprops=dict(arrowstyle='<->',color='#1e4243'))
stack.text(61,3,'6.0 added\nrear stack',va='center',fontsize=9,color='#1e4243')
fig.text(.48,.285,'REAR STACK · cross-section schematic',fontsize=9,weight='bold',color='#355752')
fig.text(.48,.218,'5 mm target exceeded by 1 mm',fontsize=13,weight='bold',color='#945129')
fig.text(.48,.174,'58.7 cm² gross photovoltaic envelope',fontsize=12,color='#355752')
fig.text(.065,.06,'Apple published body envelope. Camera, controls, corner radii, and component pockets are provisional.',fontsize=9,color='#355752')
target=Path(__file__).resolve().with_name('packaging.pdf')
fig.savefig(target)
