"""Day 6 geometry-only feasibility checker. SciPy solver, not physics/control.
Units: meters, radians. +Z is up. MJCF display front local +Z.
"""
from __future__ import annotations
import math
import numpy as np
from scipy.spatial.transform import Rotation as R
from scipy.optimize import least_squares

BASE=np.array([0.,0.,2.35]) # 5 cm mounting fixture below ceiling 2.40
ROOM=np.array([2.0,1.5,2.4])
HEAD_RADIUS=0.10
POSES=[
 ('T-01','침대/천장',(-1.50,.55,.65),(0,0,1)),
 ('T-02','침대/옆',(-1.50,.55,.60),(1,0,0)),
 ('T-03','의자/왼쪽',(1.65,-1.25,1.20),(-1,0,0)),
 ('T-04','서있기',(.50,-.55,1.65),(-1/np.sqrt(2),1/np.sqrt(2),0)),
 ('T-05','바닥앉기',(-.40,-.75,.85),(0,.866025403784,.5)),
]
MODELS=[('M-01',.8,60),('M-02',.8,90),('M-03',1.4,60),('M-04',1.4,90)]

def screen_pose(face, direction):
    p=np.asarray(face,float); v=np.asarray(direction,float);v/=np.linalg.norm(v)
    n=-v # screen front points toward viewer
    up=np.array([0.,0.,1.]);up=up-np.dot(up,n)*n
    if np.linalg.norm(up)<.1:
        up=np.array([0.,1.,0.]);up=up-np.dot(up,n)*n
    up/=np.linalg.norm(up)
    right=np.cross(up,n);right/=np.linalg.norm(right)
    up=np.cross(n,right)
    rot=R.from_matrix(np.column_stack((right,up,n)))
    return p+.4*v,rot

def fk(q, L):
    a,t,s,e=q[:4]
    shoulder=R.from_euler('ZYZ',[a,t,s])
    p1=BASE+shoulder.apply([0,0,-L])
    forearm=shoulder*R.from_euler('y',e)
    p2=p1+forearm.apply([0,0,-L])
    end_rot=forearm*R.from_rotvec(q[4:7])
    center=p2+end_rot.apply([0,-.15,0])
    return p1,p2,center,end_rot

def screen_corners(p2,rot):
    return np.array([p2+rot.apply([u,v,0]) for u in [-.25,.25] for v in [-.30,0.]])

def samples_for_geometry(q,L):
    p1,p2,center,rot=fk(q,L)
    line1=np.array([BASE*(1-t)+p1*t for t in np.linspace(0,1,17)])
    line2=np.array([p1*(1-t)+p2*t for t in np.linspace(0,1,17)])
    corners=screen_corners(p2,rot)
    return np.vstack([line1,line2,corners]),p1,p2,center,rot

def clearance(q,L,face):
    """Approximate centerline-and-screen-corners distances. NOT exact collision checks."""
    pts,p1,p2,center,rot=samples_for_geometry(q,L)
    # wall boundary negative -> outside; use conservative 0.025m link radius
    wall=min(float(np.min(2.-np.abs(pts[:,0]))),float(np.min(1.5-np.abs(pts[:,1]))))-.025
    floor=float(np.min(pts[:,2]))-.025
    # exclude shoulder attachment from ceiling collision; link near ceiling is permitted near mount
    ceil=float(2.4-np.max(pts[2:,2]))-.025
    # head proxy excluding overlap? centerline segment could cross head
    head=np.asarray(face,float)
    head_clear=float(np.min(np.linalg.norm(pts-head,axis=1)))-HEAD_RADIUS-.025
    # bed and chair are not included here: chairs require back geometry, must verify in MuJoCo
    return dict(wall=wall,floor=floor,ceiling=ceil,head=head_clear)

def solve_one(L,ang,face,v,seed=0):
    tgt,tr=screen_pose(face,v)
    # shoulder Y-tilt + yaw and spin, elbow Y, wrist quaternion rotvec
    bounds=([-math.pi,0,-math.pi,0,-math.pi,-math.pi,-math.pi],
            [math.pi,math.radians(ang),math.pi,math.radians(150),math.pi,math.pi,math.pi])
    starts=[np.array([az,tilt,spin,el,0.,0.,0.]) for az,tilt,spin,el in [
        (0,.9,0,.7),(math.pi/2,1.0,0,1.2),(-math.pi/2,.8,0,1.4),
        (math.pi-.01,.5,0,1.8),(-2.1,1.3,0,.7),(.2,1.1,.7,2.0),
    ]]
    def resid(q):
        p1,p2,c,r=fk(q,L)
        pos=(c-tgt)
        orient=(tr*r.inv()).as_rotvec()
        # weighted orientation 0.17 m/rad, not a substitute for thresholds
        return np.r_[pos, .17*orient]
    best=None
    for q0 in starts:
        q0=np.minimum(np.maximum(q0,bounds[0]),bounds[1])
        result=least_squares(resid,q0,bounds=bounds,max_nfev=160,ftol=3e-6,xtol=3e-6,gtol=3e-6)
        q=result.x
        p1,p2,c,r=fk(q,L)
        pe=float(np.linalg.norm(c-tgt))
        oe=float(np.linalg.norm((tr*r.inv()).as_rotvec())*180/math.pi)
        clr=clearance(q,L,face)
        # geometric target success + approximate clearance; not entire path
        success=pe<=.05 and oe<=10 and min(clr.values())>=0
        score=pe+0.17*math.radians(oe)+sum(max(0,-x)*.5 for x in clr.values())
        candidate=dict(q=q,pe=pe,oe=oe,clearance=clr,pass_geom=success,score=score,
                       target=tgt,actual=c,face=face)
        if best is None or (candidate['pass_geom'] and not best['pass_geom']) or (candidate['pass_geom']==best['pass_geom'] and score<best['score']):
            best=candidate
        if success:break
    return best
