"""6th day static kinematic comparison. Run from project root: python scripts/run_reachability.py"""
from pathlib import Path
import csv,sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from day6_core import MODELS,POSES,solve_one,screen_pose
root=Path(__file__).resolve().parents[1]
rows=[]
for mid,L,angle in MODELS:
    for tid,label,face,v in POSES:
        sol=solve_one(L,angle,face,v)
        row={'model':mid,'length_m':L,'base_limit_deg':angle,'test':tid,'scenario':label,
             'face_xyz_m':' '.join(f'{x:.3f}' for x in face),
             'view_xyz':' '.join(f'{x:.3f}' for x in v),
             'target_xyz_m':' '.join(f'{x:.3f}' for x in sol['target']),
             'actual_xyz_m':' '.join(f'{x:.3f}' for x in sol['actual']),
             'position_error_m':round(sol['pe'],5), 'orientation_error_deg':round(sol['oe'],3),
             'min_approx_clearance_m':round(min(sol['clearance'].values()),4),
             'geometry_pass':bool(sol['pass_geom']),
             'solver_angles_rad':' '.join(f'{x:.5f}' for x in sol['q'])}
        rows.append(row)
        print(mid,tid,'position',round(sol['pe'],3),'orientation',round(sol['oe'],2),'pass',sol['pass_geom'])
with (root/'results'/'reachability_results.csv').open('w',newline='',encoding='utf-8-sig') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0].keys());writer.writeheader();writer.writerows(rows)
fig,ax=plt.subplots(figsize=(10,5))
xs=np.arange(5)
for i,mid in enumerate([m[0] for m in MODELS]):
    results=[next(r for r in rows if r['model']==mid and r['test']==tid) for tid,*_ in POSES]
    ax.bar(xs+(i-1.5)*.19,[r['position_error_m']*100 for r in results],width=.18,label=mid)
ax.axhline(5,linestyle='--',linewidth=1,label='5 cm threshold')
ax.set_xticks(xs,[p[0] for p in POSES]);ax.set_ylabel('Position error (cm)');ax.set_xlabel('Face pose case')
ax.set_title('Day 6: static kinematic IK position residual (orientation checked separately)')
ax.legend(ncol=5,fontsize=8);fig.tight_layout()
fig.savefig(root/'results'/'reachability_comparison.png',dpi=160)
plt.close(fig)

fig,ax=plt.subplots(figsize=(8,5))
for mid,L,angle in MODELS:
    this=[r for r in rows if r['model']==mid]
    ax.scatter([L*2]*len(this),[float(r['position_error_m'])*100 for r in this],label=f'{mid} {angle}deg',s=65,alpha=.8)
ax.axhline(5,ls='--');ax.set_xlabel('Total link length (m)');ax.set_ylabel('IK center position error (cm)')
ax.set_title('Four variants, five cases; static IK only');ax.legend();fig.tight_layout()
fig.savefig(root/'results'/'link_length_comparison.png',dpi=160)
plt.close(fig)
for mid,*_ in MODELS:
    sub=[r for r in rows if r['model']==mid]
    print('SUMMARY',mid,sum(x['geometry_pass'] for x in sub),'of',len(sub))
