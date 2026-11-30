"""Day-4 topology and geometry check (requires locally installed mujoco)."""
from pathlib import Path
import math
import mujoco
scene=Path(__file__).resolve().parents[1]/'scenes'/'display_arm.xml'
model=mujoco.MjModel.from_xml_path(str(scene))
kinds=[model.jnt_type[i] for i in range(model.njnt)]
ball=sum(k==mujoco.mjtJoint.mjJNT_BALL for k in kinds)
hinge=sum(k==mujoco.mjtJoint.mjJNT_HINGE for k in kinds)
assert (ball,hinge,model.nv)==(2,1,7), (ball,hinge,model.nv)
for nm in ('upper_link','lower_link'):
    gi=model.geom(nm).id
    # Capsules fromto have half-length in size[1], plus rounded caps.
    # Test the *joint-to-joint* distance via body positions instead.
assert math.isclose(abs(model.body('forearm').pos[2]),.8,abs_tol=1e-8)
assert math.isclose(abs(model.body('display_body').pos[2]),.8,abs_tol=1e-8)
gi=model.geom('display_case').id
assert all(math.isclose(model.geom_size[gi][i],v,abs_tol=1e-8) for i,v in enumerate((.25,.15,.0125)))
assert math.isclose(float(model.body('display_body').mass[0]), 3.0, rel_tol=1e-6)
assert math.isclose(model.jnt_range[model.joint('elbow_hinge').id][0],0,abs_tol=1e-8)
assert math.isclose(model.jnt_range[model.joint('elbow_hinge').id][1],math.radians(150),abs_tol=1e-8)
print('PASS: ball=2, hinge=1, nv=7; links=0.8+0.8m; display=0.5x0.3m, 3kg; hinge=0~150deg')
print('NOTE: shoulder 60deg tilt and 0.10m clearance require a separate safety controller.')
