"""Open a solved pose in MuJoCo Viewer (Windows).
Example: python scripts/view_pose.py M-03 T-01
The viewer shows a static pose. Base cone limit was checked by solver, not MJCF.
"""
import csv,sys
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation as R
import mujoco
import mujoco.viewer
root=Path(__file__).resolve().parents[1]
mid=sys.argv[1].upper() if len(sys.argv)>1 else 'M-03'
tid=sys.argv[2].upper() if len(sys.argv)>2 else 'T-01'
path=root/'models'/f'display_arm_{mid.lower().replace("-","_")}.xml'
with (root/'results'/'reachability_results.csv').open(encoding='utf-8-sig') as f:
    match=next((r for r in csv.DictReader(f) if r['model']==mid and r['test']==tid),None)
if match is None:raise SystemExit(f'Missing result for {mid}/{tid}. Run scripts/run_reachability.py first.')
model=mujoco.MjModel.from_xml_path(str(path));data=mujoco.MjData(model)
q=np.fromstring(match['solver_angles_rad'],sep=' ')
shoulder=R.from_euler('ZYZ',q[:3]);wrist=R.from_rotvec(q[4:7])
# MuJoCo free ball joint qpos order: w,x,y,z. scipy quaternions x,y,z,w
def wxyz(r):
    x,y,z,w=r.as_quat();return [w,x,y,z]
data.qpos[0:4]=wxyz(shoulder)
data.qpos[4]=q[3]
data.qpos[5:9]=wxyz(wrist)
mujoco.mj_forward(model,data)
site_id=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_SITE,'display_center')
print('Preview:',mid,tid,'display center',data.site_xpos[site_id])
print('Preview only: gravity=0, no actuators, no real-time motion or safe path.')
mujoco.viewer.launch(model,data)
