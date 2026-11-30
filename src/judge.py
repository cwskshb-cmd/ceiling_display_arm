"""D03 numeric acceptance rules; no MuJoCo motion/IK implementation."""
import math
POSITION_MAX_M = 0.05
ORIENTATION_MAX_DEG = 10.0
TIME_TARGET_S = 5.0
MIN_CLEARANCE_M = 0.10
TRIAL_COUNT = 5
MIN_SUCCESSES = 4

def _nonnegative_finite(x):
    return isinstance(x,(float,int)) and not isinstance(x,bool) and math.isfinite(x) and x>=0

def judge_trial(trial):
    """R-02/03 reach result; R-04 time is a separate Should metric."""
    if not isinstance(trial,dict): return False
    required=['position_error_m','orientation_error_deg','elapsed_s','reached']
    if not all(k in trial for k in required):return False
    if trial['reached'] is not True:return False
    if not all(_nonnegative_finite(trial[k]) for k in required[:3]):return False
    return trial['position_error_m']<=POSITION_MAX_M and trial['orientation_error_deg']<=ORIENTATION_MAX_DEG

def judge_time(trial):
    """R-04 Should: reached and accurate within five seconds."""
    return judge_trial(trial) and trial['elapsed_s']<=TIME_TARGET_S

def judge_episode(trials,collisions=0,joint_limit_violations=0,min_clearance_m=None):
    """5 trials, >=4 accurate reaches, zero safety events; clearance measured separately.

    min_clearance_m is REQUIRED to call this an evidence-backed safety evaluation.
    Numerical boundary-only tests may pass a synthetic clearance to test policy.
    """
    if not isinstance(trials,(list,tuple)) or len(trials)!=TRIAL_COUNT:return False
    if any(not isinstance(v,int) or isinstance(v,bool) or v!=0 for v in (collisions,joint_limit_violations)):
        return False
    if not _nonnegative_finite(min_clearance_m) or min_clearance_m<MIN_CLEARANCE_M:return False
    return sum(judge_trial(t) for t in trials)>=MIN_SUCCESSES
