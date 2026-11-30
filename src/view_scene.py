"""Preview Day-4 static scene (no actuators, no IK, zero gravity)."""
from pathlib import Path
import time
import mujoco
import mujoco.viewer
scene=Path(__file__).resolve().parents[1]/'scenes'/'display_arm.xml'
model=mujoco.MjModel.from_xml_path(str(scene))
data=mujoco.MjData(model)
# Fold elbow for a conceptual parked shape; collision-free parking NOT verified.
qadr=model.jnt_qposadr[model.joint('elbow_hinge').id]
data.qpos[qadr]=__import__('math').radians(145)
mujoco.mj_forward(model,data)
with mujoco.viewer.launch_passive(model,data) as viewer:
    viewer.cam.lookat[:]=[0,0,1.5]
    viewer.cam.distance=3.5
    viewer.cam.azimuth=135
    viewer.cam.elevation=-18
    while viewer.is_running():
        mujoco.mj_step(model,data)
        viewer.sync()
        time.sleep(model.opt.timestep)
