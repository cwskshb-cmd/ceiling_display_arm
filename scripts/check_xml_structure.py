"""Pure-Python model structure validation; does not require MuJoCo."""
from pathlib import Path
from xml.etree import ElementTree as ET
from day6_core import MODELS
root=Path(__file__).resolve().parents[1]
for mid,L,limit in MODELS:
    path=root/'models'/f'display_arm_{mid.lower().replace("-","_")}.xml'
    x=ET.parse(path).getroot()
    assert len(x.findall('.//joint[@type="ball"]'))==2
    assert len(x.findall('.//joint[@type="hinge"]'))==1
    upper=x.find('.//geom[@name="upper_link"]')
    lower=x.find('.//geom[@name="lower_link"]')
    assert abs(float(upper.get('fromto').split()[-1])+L)<1e-7
    assert abs(float(lower.get('fromto').split()[-1])+L)<1e-7
    disp=x.find('.//geom[@name="display_case"]')
    assert float(disp.get('mass'))==3.0
    assert disp.get('pos')=='0 -0.15 0'
    print('XML_STRUCTURE_OK',path.name,'L=',L,'base limit is solver-only:',limit)
