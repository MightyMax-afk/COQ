import bpy as b, math, json,struct,base64
from math import *
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
data={}
def ball(p,r,d=None):
 b.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=18,location=p)
 o=b.context.object;o.scale=r
 if d:o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler()
def sculpt(name,step,n):
 b.ops.object.select_all(action='SELECT')
 b.ops.object.join()
 o=b.context.object
 b.ops.object.transform_apply(location=True,rotation=True,scale=True)
 o.data.remesh_voxel_size=step
 b.ops.object.voxel_remesh()
 m=o.modifiers.new('clay','SMOOTH');m.factor=.85;m.iterations=10
 b.ops.object.modifier_apply(modifier=m.name)
 export(o,name,n)
def export(o,name,n):
 o.name=name
 m=o.modifiers.new('surface','DECIMATE');m.ratio=min(1,n/(len(o.data.polygons)*2))
 b.ops.object.modifier_apply(modifier=m.name)
 o.data.calc_loop_triangles()
 def encode(a):return base64.b64encode(struct.pack('<'+'h'*len(a),*a)).decode()
 data[name]=[encode([round(k*12000) for v in o.data.vertices for k in v.co]),encode([i for t in o.data.loop_triangles for i in t.vertices])]
 print(name,len(o.data.loop_triangles))
 o.hide_set(True)
ball((0,.026,.052),(.365,.354,.366))
ball((0,-.018,.399),(.185,.15,.318),(0,-.16,1))
for s in [-1,1]:
 ball((s*.25,-.078,.183),(.122,.185,.203),(s*.23,-.6,-1))
 ball((s*.203,.139,.312),(.07,.091,.194),(s,.4,-.71))
 ball((s*.086,-.104,.557),(.115,.091,.129))
 ball((s*.142,-.038,.393),(.075,.06,.176),(.43*s,.02,-1))
 for j in range(3):ball((s*.056,.091+.043*j,.385-.021*j),(.035,.039,.136),(s*.2,.14,-1))
sculpt('skull',.008,10000)
ball((.72,.82,.104),(.242,.252,.413),(.31,-.56,.22))
ball((.79,.751,.22),(.178,.175,.298),(.14,-.57,.07))
ball((.86,.5,.22),(.17,.179,.228))
ball((.81,.449,.45),(.199,.182,.337),(-.17,-.22,.75))
for j in range(4):
 a=j*1.54
 ball((.753+.081*cos(a),.407+.087*sin(a),.655),(.071,.078,.292),(-.184-.1*cos(a),-.192-.119*sin(a),.69))
sculpt('arm',.011,5500)
def patch(name,w,h,fn):
 v=[fn(i/w,j/h) for j in range(h+1) for i in range(w+1)]
 faces=[(k,k+1,k+w+2,k+w+1) for j in range(h) for i in range(w) for k in [j*(w+1)+i]]
 m=b.data.meshes.new(name);m.from_pydata(v,[],faces);m.update()
 o=b.data.objects.new(name,m);b.context.collection.objects.link(o);b.context.view_layer.objects.active=o
 export(o,name,8500)
def hood(u,t):
 a=(u-.5)*2*pi
 # continuous opening around face, shaped peak and folded cloth
 q=cos(a); l=sin(a);f=cos(t*pi/2);z=.38-.85*t
 fold=(.02*sin(11*a+5*t)+.012*cos(19*a-6*t)+.007*sin(27*a+4*t))*(.17+.83*sin(t*pi))
 x=(.307+.143*sin(pi*t)+fold)*l*f
 y=(.426+.107*sin(pi*t)+fold)*q*f-.036-.123*t-.101*max(0,-q)*f
 return (x,y,z+.122*max(0,q)**5*f-.085*abs(l)*f+.008*cos(7*a)*f)
patch('veil',104,46,hood)
def shoulder(u,t):
 a=2*pi*u;f=cos(t*pi*.5)
 r=.292+.019*cos(a*9)*sin(pi*t)+.019*cos(3*a)+.01*cos(16*a)
 return ((r*sin(a)+.069)*f,.043+.267*sin(t*pi*.5)-.148*sin(a)*f+.016*cos(a*9)*f,.332*f*cos(a))
patch('plate',96,28,shoulder)
def cuirass(u,t):
 a=(u-.5)*2*pi
 r=.343+.143*sin(pi*t*.89)-.116*t**5+.014*cos(16*a)*sin(pi*t)
 return (r*sin(a),1.122+.608*t+.089*abs(sin(a))*(1-t),(.689*r+.068*exp(-abs(a)*7)+.04*sin(pi*t))*cos(a))
patch('cuirass',112,32,cuirass)
open('sculpt.js','w').write('const clay='+json.dumps(data)+';\n')
p=open('sculpt.js').read().replace('const clay=','globalThis.COQclay=')
open('sculpt.js','w').write(p)
