"""D03 acceptance boundaries. Synthetic data only, not physical simulation evidence."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from judge import judge_episode,judge_trial,judge_time

def trial(pos=.02,angle=5.0,seconds=3.0,reached=True):
    return dict(position_error_m=pos,orientation_error_deg=angle,elapsed_s=seconds,reached=reached)

def episode(items,**kwargs):
    return judge_episode(items,min_clearance_m=kwargs.pop('min_clearance_m',.10),**kwargs)

def test_exact_accuracy_boundaries_pass():assert judge_trial(trial(.05,10.0,5.0))
def test_position_over_limit_fails():assert not judge_trial(trial(pos=.050001))
def test_orientation_over_limit_fails():assert not judge_trial(trial(angle=10.001))
def test_time_is_separate_should():
    assert judge_trial(trial(seconds=5.01))
    assert not judge_time(trial(seconds=5.01))
    assert judge_time(trial(seconds=5.0))
def test_unreached_fails():assert not judge_trial(trial(reached=False))
def test_four_of_five_pass():assert episode([trial()]*4+[trial(reached=False)])
def test_three_of_five_fail():assert not episode([trial()]*3+[trial(reached=False)]*2)
def test_collision_fails():assert not episode([trial()]*5,collisions=1)
def test_joint_limit_fails():assert not episode([trial()]*5,joint_limit_violations=1)
def test_clearance_boundary():
    assert episode([trial()]*5,min_clearance_m=.10)
    assert not episode([trial()]*5,min_clearance_m=.09999)
def test_clearance_required():assert not judge_episode([trial()]*5)
def test_wrong_trial_count():assert not episode([trial()]*4)
def test_invalid_measurement():
    assert not judge_trial(trial(pos=float('nan')))
    assert not judge_trial(trial(angle=-1))
    assert not judge_trial({})
