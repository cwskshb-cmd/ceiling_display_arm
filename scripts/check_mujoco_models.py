"""Run in user's Windows Python with mujoco installed: verify four MJCF files compile."""
from pathlib import Path
import mujoco
root=Path(__file__).resolve().parents[1]
for p in sorted((root/'models').glob('display_arm_m_*.xml')):
    model=mujoco.MjModel.from_xml_path(str(p))
    data=mujoco.MjData(model)
    mujoco.mj_forward(model,data)
    print(f'OK {p.name} nq={model.nq} nv={model.nv} bodies={model.nbody}; center site id={mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_SITE,"display_center")}')
