from pathlib import Path
import os
__file__=str(Path(__file__).with_name('joint_g1.py'));src=Path(__file__).read_text();exec(src[:src.index('pairs=[]')])
# Sufficient certificate for field side>0 regardless of which path candidate wins.
# Positive weights -> image over support rectangle lies in overlapping-basis control hull.
G={};exec(Path(__file__).with_name('surface_setup.py').read_text(),G)
n0=G['zb']-G['zb'].dot(G['t'])*G['t'];n1=G['zb']-G['zb'].dot(G['tt'])*G['tt']
angles=np.linspace(G['amin'],G['amax'],257);rad=np.cos(angles)[:,None]*G['xx']+np.sin(angles)[:,None]*G['yy'];tan=np.sin(angles)[:,None]*G['xx']-np.cos(angles)[:,None]*G['yy'];N=G['zb']-tan[:,2,None]*tan
rows=[]
for fid,d in D.items():
 ku=d['bu'].t;kv=d['bv'].t;pu=d['m'].UDegree();pv=d['m'].VDegree();cache={};passed=0;failed=[]
 for a,b in zip(*np.where(d['idx']>=0)):
  u0,u1,v0,v1=d['m'].Bounds();box=(max(u0,float(ku[a])),min(u1,float(ku[a+pu+1])),max(v0,float(kv[b])),min(v1,float(kv[b+pv+1])))
  us=[j for j in range(d['m'].NbUPoles()) if ku[j]<box[1] and ku[j+pu+1]>box[0]];vs=[j for j in range(d['m'].NbVPoles()) if kv[j]<box[3] and kv[j+pv+1]>box[2]]
  q=d['m'].Copy()
  try:
   q.Segment(*box,1e-9,1e-9);P=np.array([q.Pole(u,v).Coord() for u in range(1,q.NbUPoles()+1) for v in range(1,q.NbVPoles()+1)])
  except Exception:
   P=np.array([d['poles'][u,v] for u in us for v in vs])
  lower0=np.min((P-G['o'])@n0);lower1=np.min((P-G['e'])@n1)
  A=P-G['tc'];vals=A@N.T-G['br']*rad[:,2]
  # f'(angle) bound <= R + 2*|P-tc|; every angle is within half grid spacing.
  lower2=np.min(vals-(G['br']+2*np.linalg.norm(A,axis=1))[:,None]*(angles[1]-angles[0])/2)
  if fid==132:lower=float(lower0)
  elif fid in [287,375]:lower=float(lower1)
  else:
   # Bound natural torus centre angle by planar projection of the positive-weight control hull.
   aa=np.arctan2(A@G['yy'],A@G['xx'])%(2*np.pi);alo=max(G['amin'],float(aa.min()));ahi=min(G['amax'],float(aa.max()));ags=np.linspace(alo,ahi,257)
   rad2=np.cos(ags)[:,None]*G['xx']+np.sin(ags)[:,None]*G['yy'];tan2=np.sin(ags)[:,None]*G['xx']-np.cos(ags)[:,None]*G['yy'];nn=G['zb']-tan2[:,2,None]*tan2
   lower=float(np.min(A@nn.T-G['br']*rad2[:,2]-(G['br']+2*np.linalg.norm(A,axis=1))[:,None]*(ahi-alo)/512))
  ok=lower>1e-9
  if ok:passed+=1
  else:failed.append({'pole':[int(a),int(b)],'support':box,'lower_bounds':[float(lower0),float(lower1),float(lower2)]})
 rows.append({'face':fid,'active':int(np.sum(d['idx']>=0)),'certified_outer_supports':passed,'unresolved':failed});print('SUPPORT',fid,rows[-1]['active'],passed,len(failed),flush=True)
report={'method':'Segmented positive-weight control hull, fallback overlapping-basis hull; per-face natural side numerator and torus angular derivative bound. Not closest-path-field equivalence; floating calculations with margin, not directed rounding.','rows':rows,'all_supports_certified':all(not q['unresolved'] for q in rows),'trim_region_proven':False,'scope':'Natural per-face inner half, not yet proof of equivalence to closest-path field or revised trims'}
Path(os.environ['TMPDIR'],'support_segment72_result.json').write_text(json.dumps(report,indent=2))
