import bpy,bmesh,math,os
from mathutils import Matrix,Vector
HERE=os.path.dirname(os.path.abspath(__file__))
STACK=[Matrix.Identity(4)]; COL=[None]
FL=Matrix.Diagonal((1,-1,1,1))
class at:   # plan coords, r = clockwise degrees; front of furniture is +y (south) at r=0
    def __init__(s,x,y,r=0,z=0): s.m=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(r),4,'Z')
    def __enter__(s): STACK.append(STACK[-1]@s.m)
    def __exit__(s,*a): STACK.pop()
def tilt(x,y,z,deg,axis='X'): 
    a=at(x,y); a.m=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(deg),4,axis); return a
def col(n):
    c=bpy.data.collections.get(n)
    if not c: c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c)
    COL[0]=c
def emit(bm,mat,smooth=False,bev=0,seg=2):
    bm.transform(FL@STACK[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    if smooth or bev: me.shade_smooth()
    o=bpy.data.objects.new('o',me); COL[0].objects.link(o)
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.harden_normals=True
    return o
J=[0]; JIT=float(os.environ.get("JIT",".00025")); HN=os.environ.get("HN","1")=="1"
J=[0]
def B(x0,y0,z0,x1,y1,z1,mat,bev=0,seg=2):
    if x0>x1:x0,x1=x1,x0
    if y0>y1:y0,y1=y1,y0
    if z0>z1:z0,z1=z1,z0
    J[0]=(J[0]+1)%11; e=J[0]*.0001; x0-=e;y0-=e;z0-=e;x1+=e;y1+=e;z1+=e   # keep overlapping faces from coinciding
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    bm.transform(Matrix.Translation(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))@Matrix.Diagonal((x1-x0,y1-y0,z1-z0,1)))
    return emit(bm,mat,bev=min(bev,.45*min(x1-x0,y1-y0,z1-z0)) if bev else 0,seg=seg)
def cyl(x,y,z0,z1,r,mat,r2=None,n=40,bev=0,cap=True):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=cap,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=z1-z0)
    bm.transform(Matrix.Translation((x,y,(z0+z1)/2)))
    o=emit(bm,mat,True,bev=bev or .0015,seg=3 if bev else 1); return o
def rod(a,b,r,mat,n=14):
    a,b=Vector(a),Vector(b); d=b-a; bm=bmesh.new()
    bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r,depth=d.length)
    bm.transform(Matrix.Translation((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4()); return emit(bm,mat,True,bev=.001,seg=1)
def sph(x,y,z,r,mat,sz=1):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=18,radius=r)
    bm.transform(Matrix.Translation((x,y,z))@Matrix.Diagonal((1,1,sz,1))); return emit(bm,mat,True)
def sup(v,e): return math.copysign(abs(v)**e,v)
def cush(x,y,z,w,d,h,mat,e1=.45,e2=.22,nu=56,nv=24):   # soft superellipsoid centred at x,y,z
    if e1>=.7 and h>d*1.5:
        with tilt(x,y,z,90): return cush(0,0,0,w,h,d,mat,e1,e2,nu,nv)
    bm=bmesh.new(); R=[]
    for j in range(1,nv):
        p=-math.pi/2+math.pi*j/nv; row=[]
        for i in range(nu):
            t=2*math.pi*i/nu; c=sup(math.cos(p),e1)
            row.append(bm.verts.new((x+w/2*c*sup(math.cos(t),e2),y+d/2*c*sup(math.sin(t),e2),z+h/2*sup(math.sin(p),e1))))
        R.append(row)
    for a,b in zip(R,R[1:]):
        for i in range(nu): bm.faces.new((a[i],a[(i+1)%nu],b[(i+1)%nu],b[i]))
    bm.faces.new(R[0]);bm.faces.new(R[-1]); return emit(bm,mat,True)
def pil(x,y,z,s,mat,deg=-18,yaw=0,h=None):   # standing throw pillow, front +y
    with at(x,y,yaw,z):
        with tilt(0,0,0,deg): cush(0,0,(h or s)/2,s,.15,h or s,mat,.9,.35)
def lathe(x,y,prof,mat,n=40):
    bm=bmesh.new(); R=[[bm.verts.new((x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),z)) for i in range(n)] for r,z in prof]
    for a,b in zip(R,R[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    return emit(bm,mat,True)
def curt(y0,y1,x,z0,z1,mat,folds=9,amp=.035,ph=0):  # drape along plan y
    bm=bmesh.new(); n=folds*12; v=[]
    for k in range(7):
        z=z0+(z1-z0)*k/6; a=amp*(1.15-.35*k/6)
        v.append([bm.verts.new((x+a*math.sin(ph+2*math.pi*folds*i/n)+.3*a*math.sin(i*.7+k*.25),y0+(y1-y0)*i/n,z)) for i in range(n+1)])
    for a,b in zip(v,v[1:]):
        for i in range(n): bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    return emit(bm,mat,True)
def poly(pts,z,mat,h=.01):
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((*p,z)) for p in pts]); r=bmesh.ops.extrude_face_region(bm,geom=[f])
    bmesh.ops.translate(bm,vec=(0,0,h),verts=[g for g in r['geom'] if isinstance(g,bmesh.types.BMVert)]); return emit(bm,mat)
M={}
def srgb(c): return tuple(((v/12.92) if v<=.04045 else ((v+.055)/1.055)**2.4) for v in c)
def hx(s): s=s.lstrip('#');return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
def mat(name,c='#ffffff',rough=.5,metal=0,tex=None,size=(1,1),rot=0,bump=0,sheen=0,spec=.5,trans=0,emit_=0,coat=0,fuzz=0,off=(0,0),flat=True):
    m=bpy.data.materials.new(name); M[name]=m; nt=m.node_tree if m.node_tree else (setattr(m,'use_nodes',True) or m.node_tree); N=nt.nodes; L=nt.links
    p=next(n for n in N if n.type=='BSDF_PRINCIPLED'); I=p.inputs
    I['Base Color'].default_value=(*srgb(hx(c)),1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    I['Specular IOR Level'].default_value=spec; I['Coat Weight'].default_value=coat
    if sheen: I['Sheen Weight'].default_value=sheen; I['Sheen Roughness'].default_value=.4
    if trans: I['Transmission Weight'].default_value=trans
    if emit_: I['Emission Color'].default_value=(*srgb(hx(c)),1); I['Emission Strength'].default_value=emit_
    geo=N.new('ShaderNodeNewGeometry')
    if tex:
        mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/size[0],1/size[0] if size[0]==size[1] else 1/size[0],1/size[1])
        # box projection written by hand: floor uses x,y ; walls use (x or y),z
        sx=N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'],sx.inputs[0]); sn=N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['True Normal'],sn.inputs[0])
        def mth(op,a,b=None):
            q=N.new('ShaderNodeMath'); q.operation=op
            for k,v in enumerate((a,b)):
                if v is None: continue
                if isinstance(v,(int,float)): q.inputs[k].default_value=v
                else: L.new(v,q.inputs[k])
            return q.outputs[0]
        ax=mth('ABSOLUTE',sn.outputs[0]); az=mth('ABSOLUTE',sn.outputs[2]); isx=mth('GREATER_THAN',ax,.7); isz=mth('GREATER_THAN',az,.7)
        def mix(f,a,b): return mth('ADD',mth('MULTIPLY',f,b),mth('MULTIPLY',mth('SUBTRACT',1.0,f),a))
        u=mix(isx,sx.outputs[0],sx.outputs[1]); v=mix(isz,sx.outputs[2],sx.outputs[1])
        if rot: u,v=v,u
        cb=N.new('ShaderNodeCombineXYZ'); L.new(mth('ADD',mth('DIVIDE',u,size[0]),off[0]),cb.inputs[0]); L.new(mth('ADD',mth('DIVIDE',v,size[1]),off[1]),cb.inputs[1])
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{HERE}/tex/{tex}.jpg',check_existing=True); L.new(cb.outputs[0],t.inputs[0])
        N.remove(mp)
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1
        L.new(t.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*srgb(hx(c)),1); L.new(mx.outputs[2],I['Base Color'])
        if bump:
            b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.002; L.new(t.outputs[0],b.inputs['Height']); L.new(b.outputs[0],I['Normal'])
    elif fuzz:
        ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=fuzz; ns.inputs['Detail'].default_value=3; L.new(geo.outputs['Position'],ns.inputs[0])
        b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.004; L.new(ns.outputs[0],b.inputs['Height']); L.new(b.outputs[0],I['Normal'])
    return m
def sheer(name,c):
    m=mat(name,c,.9); nt=m.node_tree;N=nt.nodes;L=nt.links; out=next(n for n in N if n.type=='OUTPUT_MATERIAL')
    t=N.new('ShaderNodeBsdfTranslucent');t.inputs[0].default_value=(*srgb(hx(c)),1);tr=N.new('ShaderNodeBsdfTransparent')
    a=N.new('ShaderNodeMixShader');a.inputs[0].default_value=.35;b=N.new('ShaderNodeMixShader');b.inputs[0].default_value=.3
    p=next(n for n in N if n.type=='BSDF_PRINCIPLED'); L.new(t.outputs[0],a.inputs[1]);L.new(p.outputs[0],a.inputs[2]);L.new(a.outputs[0],b.inputs[1]);L.new(tr.outputs[0],b.inputs[2]);L.new(b.outputs[0],out.inputs[0])
def glass(name,c='#f4faf8'):
    m=mat(name,c,.02); nt=m.node_tree;N=nt.nodes;L=nt.links; out=next(n for n in N if n.type=='OUTPUT_MATERIAL')
    tr=N.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(*srgb(hx(c)),1);g=N.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.0
    a=N.new('ShaderNodeMixShader');a.inputs[0].default_value=.05;L.new(tr.outputs[0],a.inputs[1]);L.new(g.outputs[0],a.inputs[2]);L.new(a.outputs[0],out.inputs[0])
def light(kind,x,y,z,e,c=(1,.86,.70),size=.05,sy=None,aim=None,spot=70,blend=.7,vis=False):
    d=bpy.data.lights.new('l',kind); d.energy=e; d.color=c
    if kind=='AREA': d.shape='RECTANGLE'; d.size=size; d.size_y=sy or size
    else: d.shadow_soft_size=size
    if kind=='SPOT': d.spot_size=math.radians(spot); d.spot_blend=blend
    o=bpy.data.objects.new('l',d); p=(FL@STACK[-1])@Vector((x,y,z)); o.location=p
    q=(FL@STACK[-1])@Vector(aim) if aim else p-Vector((0,0,1))
    o.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler(); COL[0].objects.link(o)
    o.visible_camera=vis
    if kind=='AREA': o.visible_glossy=False
    return o
