from build123d import import_step,Face
from OCP.BRepBuilderAPI import BRepBuilderAPI_NurbsConvert
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.TopoDS import TopoDS
from OCP.gp import gp_Pnt
from OCP.GeomAPI import GeomAPI_ProjectPointOnSurf
import numpy as np, math, json, os
from pathlib import Path
path='manufacturing/pup_cup_recovery/releases/export-4f37b42969e31c1410340fb5ca3f030c/model.step'
import hashlib
assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == 'df3e9a286819c0e9ce2852ce82965c73a4c669186ac51db78f2d95893810efd0', 'Build72 input mismatch'
s=next(o for o in import_step(path).children if o.label=='rigid_shell');faces=list(s.faces());ids=[132,204,287,375]
a=BRepAdaptor_Surface(faces[132].wrapped).Cylinder();o=np.array(a.Location().Coord());t=np.array(a.Axis().Direction().Coord());L=8.415
ar=BRepAdaptor_Surface(faces[204].wrapped);tor=ar.Torus();tc=np.array(tor.Location().Coord());xx=np.array(tor.Position().XDirection().Coord());yy=np.array(tor.Position().YDirection().Coord());amin,amax=ar.FirstUParameter(),ar.LastUParameter();br=tor.MajorRadius();r=tor.MinorRadius()
a=BRepAdaptor_Surface(faces[287].wrapped).Cylinder();e=np.array(a.Location().Coord());tt=np.array(a.Axis().Direction().Coord());end=e+.5*tt;zb=np.array([0.,0.,1.]);arcL=br*(amax-amin)
root_points=[]
for edge in faces[132].edges():
 if any(j not in ids and any(edge.is_same(h) for h in f.edges()) for j,f in enumerate(faces)):
  root_points.extend(np.array(tuple(edge.position_at(float(q)))) for q in np.linspace(0,1,41))
root_limit=max(np.dot(p-o,t) for p in root_points)+.3
print('FIXED_ROOT_LIMIT_MM',root_limit,flush=True)
def field(p):
 candidates=[]
 u=np.clip(np.dot(p-o,t),0,L);c=o+u*t;candidates.append((np.linalg.norm(p-c),c,t,u))
 ang=math.atan2(np.dot(p-tc,yy),np.dot(p-tc,xx))%(2*math.pi);ang=np.clip(ang,amin,amax)
 c=tc+br*(xx*math.cos(ang)+yy*math.sin(ang));tangent=xx*math.sin(ang)-yy*math.cos(ang)
 candidates.append((np.linalg.norm(p-c),c,tangent,L+br*(amax-ang)))
 u=np.clip(np.dot(p-e,tt),0,.5);c=e+u*tt;candidates.append((np.linalg.norm(p-c),c,tt,L+arcL+u))
 _,c,tangent,progress=min(candidates,key=lambda x:x[0]);n=zb-np.dot(zb,tangent)*tangent;n/=np.linalg.norm(n)
 side=np.dot(p-c,n);q=np.clip((side/r-.25)/.75,0,1);v=np.clip((np.dot(p-o,t)-root_limit)/(L-root_limit),0,1);w=v**3*(10-15*v+6*v*v)
 d=-.2*(2*r)*q**3*w*n
 tip=np.clip(np.dot(p-end,tt)/r,0,1);d+=.03*r*tip**3*q**3*tt
 return d,side
base={};convs={}
for i in ids:
 conv=BRepBuilderAPI_NurbsConvert(faces[i].wrapped,True);f=Face(TopoDS.Face_s(conv.Shape()));b=BRepAdaptor_Surface(f.wrapped).BSpline();base[i]=b;convs[i]=conv
 print('CONVERSION',i,'faces',len(f.faces()),'edges',len(faces[i].edges()),len(f.edges()),'valid',f.is_valid,flush=True)
