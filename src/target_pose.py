"""Virtual face pose -> display target pose, using Python standard library only.

Conventions:
  face local +Z = gaze forward, local +Y = up
  display local +Z = front of display, local +Y = up
  Euler angles are extrinsic XYZ / R = Rz(yaw) @ Ry(pitch) @ Rx(roll)
  rotations are in degrees.  Result is a 3x3 rotation matrix.
"""
import math

def _matmul(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)) for i in range(3))

def calculate_display_target(face_pos, roll, pitch, yaw, distance_m=0.40):
    if len(face_pos) != 3:
        raise ValueError("face_pos must contain x, y, z")
    values = tuple(face_pos) + (roll, pitch, yaw, distance_m)
    if any(not isinstance(x,(int,float)) or not math.isfinite(x) for x in values):
        raise ValueError("all pose values must be finite numbers")
    if distance_m <= 0:
        raise ValueError("distance_m must be positive")
    r,p,y = (math.radians(t) for t in (roll,pitch,yaw))
    cr,sr,cp,sp,cy,sy = math.cos(r), math.sin(r), math.cos(p), math.sin(p), math.cos(y), math.sin(y)
    Rx=((1,0,0),(0,cr,-sr),(0,sr,cr))
    Ry=((cp,0,sp),(0,1,0),(-sp,0,cp))
    Rz=((cy,-sy,0),(sy,cy,0),(0,0,1))
    R=_matmul(_matmul(Rz,Ry),Rx)
    # +Z column gives face's gaze vector in world coordinates.
    d=tuple(R[i][2] for i in range(3))
    target_pos=tuple(float(face_pos[i])+distance_m*d[i] for i in range(3))
    # 180deg about local Y: display +Z points toward face, +Y remains upwards.
    flip_y=(( -1,0,0),(0,1,0),(0,0,-1))
    return target_pos, _matmul(R,flip_y)
