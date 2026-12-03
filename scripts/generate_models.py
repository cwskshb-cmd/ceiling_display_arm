"""Generate four standalone MJCF model XMLs with room, furniture, 7DoF arm."""
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.dom import minidom
from day6_core import MODELS,POSES
BASE_DIR=Path(__file__).resolve().parents[1]

def generate(name,L,deg):
    root=ET.Element('mujoco',{'model':f'ceiling_display_arm_{name.lower()}_day6'})
    ET.SubElement(root,'compiler',{'angle':'degree','autolimits':'true'})
    ET.SubElement(root,'option',{'timestep':'0.002','gravity':'0 0 0'}) # kinematics preview only
    ET.SubElement(root,'visual')
    world=ET.SubElement(root,'worldbody')
    ET.SubElement(world,'light',{'pos':'0 0 4','dir':'0 0 -1'})
    def geom(name,kind,pos,size,rgba,**kwargs):
        return ET.SubElement(world,'geom',dict(name=name,type=kind,pos=pos,size=size,rgba=rgba,**kwargs))
    geom('floor','box','0 0 -0.025','2 1.5 0.025','0.84 0.87 0.90 1',contype='1',conaffinity='1')
    # physical room thin walls on boundary
    for n,pos,sz in [('wall_xneg','-2.025 0 1.2','0.025 1.525 1.2'),('wall_xpos','2.025 0 1.2','0.025 1.525 1.2'),('wall_yneg','0 -1.525 1.2','2.025 0.025 1.2'),('wall_ypos','0 1.525 1.2','2.025 0.025 1.2')]:
        geom(n,'box',pos,sz,'0.70 0.74 0.77 0.25')
    # visual ceiling frame, real ceiling thin for collision
    geom('ceiling','box','0 0 2.425','2 1.5 0.025','0.65 0.69 0.75 0.20')
    geom('bed','box','-1.5 0.5 0.25','0.5 1.0 0.25','0.38 0.54 0.73 1')
    geom('pillow','box','-1.5 1.28 0.53','0.42 0.17 0.035','0.95 0.95 0.92 1')
    geom('chair_seat','box','1.75 -1.25 0.425','0.25 0.25 0.025','0.70 0.48 0.31 1')
    geom('chair_back','box','1.975 -1.25 0.80','0.025 0.25 0.375','0.70 0.48 0.31 1')
    # mounting fixture 5cm: shoulder joint height 2.35
    geom('mount','cylinder','0 0 2.38','0.06 0.02','0.23 0.29 0.37 1')
    for pid,title,face,v in POSES:
        # head proxy: no full human body model yet
        geom('head_'+pid.lower().replace('-','_'),'sphere',' '.join(map(str,face)),'0.10','0.97 0.73 0.48 0.40',contype='0',conaffinity='0')
    shoulder=ET.SubElement(world,'body',{'name':'upper_arm','pos':'0 0 2.35'})
    ET.SubElement(shoulder,'joint',{'name':'shoulder_ball','type':'ball','damping':'1'})
    ET.SubElement(shoulder,'geom',{'name':'upper_link','type':'capsule','fromto':f'0 0 0 0 0 -{L}','size':'0.025','mass':'1.0','rgba':'0.22 0.48 0.76 1'})
    elbow=ET.SubElement(shoulder,'body',{'name':'forearm','pos':f'0 0 -{L}'})
    ET.SubElement(elbow,'joint',{'name':'elbow_hinge','type':'hinge','axis':'0 1 0','limited':'true','range':'0 150','damping':'0.7'})
    ET.SubElement(elbow,'geom',{'name':'lower_link','type':'capsule','fromto':f'0 0 0 0 0 -{L}','size':'0.025','mass':'0.7','rgba':'0.20 0.64 0.63 1'})
    disp=ET.SubElement(elbow,'body',{'name':'display_body','pos':f'0 0 -{L}'})
    ET.SubElement(disp,'joint',{'name':'wrist_ball','type':'ball','damping':'0.5'})
    # screen geometry local XY plane, upper center at wrist, down along local -Y
    ET.SubElement(disp,'geom',{'name':'display_case','type':'box','pos':'0 -0.15 0','size':'0.25 0.15 0.0125','mass':'3.0','rgba':'0.14 0.16 0.20 1'})
    ET.SubElement(disp,'geom',{'name':'display_front','type':'box','pos':'0 -0.15 0.0127','size':'0.24 0.14 0.0002','mass':'0','rgba':'0.23 0.65 0.86 1','contype':'0','conaffinity':'0'})
    ET.SubElement(disp,'site',{'name':'display_center','pos':'0 -0.15 0','size':'0.01','rgba':'0 1 0 1'})
    ET.SubElement(disp,'site',{'name':'display_top_joint','pos':'0 0 0','size':'0.01','rgba':'1 0.6 0 1'})
    # MJCF ball cone limit: don't falsely claim MJCF hard-limits tilt; enforce via search script
    root.insert(0, ET.Comment(f'Day 6 concept-only. Base tilt <= {deg} deg is enforced by IK script, NOT by MJCF ball joint. No actuators; zero gravity; do not use to validate torque or safety.'))
    src=ET.tostring(root,encoding='unicode')
    pretty=minidom.parseString(src).toprettyxml(indent='  ')
    dest=BASE_DIR/'models'/f'display_arm_{name.lower().replace("-","_")}.xml'
    dest.write_text(pretty,encoding='utf-8')
    return dest
if __name__=='__main__':
    for x in MODELS:print(generate(*x))
