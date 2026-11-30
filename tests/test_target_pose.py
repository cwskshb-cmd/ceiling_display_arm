"""D03 R-01/R-04 numerical target transformation tests (T-01/T-02/T-07)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"src"))
from target_pose import calculate_display_target

def test_basic_face_target_distance():
    pos,rot=calculate_display_target((0,0,1),0,0,0)
    assert all(math.isclose(a,b,abs_tol=1e-12) for a,b in zip(pos,(0,0,1.4)))
    assert math.isclose(rot[2][2],-1,abs_tol=1e-12)

def test_yaw_changes_target_direction():
    pos,_=calculate_display_target((0,0,1),0,90,0)
    assert math.isclose(pos[0],.4,abs_tol=1e-12)
    assert math.isclose(pos[2],1,abs_tol=1e-12)

def test_update_pose_changes_target():
    a,_=calculate_display_target((0,0,1),0,0,0)
    b,_=calculate_display_target((.1,0,1),0,0,0)
    assert math.isclose(b[0]-a[0],.1,abs_tol=1e-12)

def test_invalid_input_raises():
    import pytest
    with pytest.raises(ValueError): calculate_display_target((0,0,1),0,0,float('nan'))
