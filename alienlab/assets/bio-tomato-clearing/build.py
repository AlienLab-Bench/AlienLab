"""Original metre-scale tomato tissue meshes, released under CC0-1.0.

No reference images or downloaded geometry are used. The silhouettes are
schematic representatives of named embryological stages, not morphometry data.
"""
from pathlib import Path
import numpy as np
import trimesh
import cv2

ROOT = Path(__file__).resolve().parent


def disk(x, y, rx, ry, xx, yy):
    return ((xx-x)/rx)**2+((yy-y)/ry)**2 <= 1


def embryos():
    """Implicit unions are polygonized offline, then extruded as solid meshes."""
    yy,xx=np.mgrid[-1.2:1.2:801j,-1.2:1.2:801j]
    def disks(items):
        return np.logical_or.reduce([disk(*v,xx,yy) for v in items])
    masks={
        'sac': disks([(0,0,.19,.27)]),
        'proembryo': disks([(0,.09,.12,.14),(0,-.12,.09,.12)]),
        'rod': disks([(0,0,.13,.52)]),
        'globular': disks([(0,.08,.37,.37),(0,-.30,.08,.16)]),
        'heart': disks([(-.21,.20,.28,.30),(.21,.20,.28,.30),(0,-.14,.32,.37),(0,-.44,.09,.13)]),
        'torpedo': disks([(0,-.12,.19,.67),(-.14,.43,.18,.23),(.14,.43,.18,.23)]),
        'cotyledon': disks([(0,-.28,.17,.62),(-.24,.38,.19,.51),(.24,.38,.19,.51)]),
    }
    for name,t0,t1,rx,ry,width in [('bent',-2.6,1.45,.46,.68,.16),('mature',-2.9,2.0,.55,.70,.20)]:
        a=np.linspace(t0,t1,150)
        masks[name]=np.logical_or.reduce([((xx-rx*np.cos(t))**2+(yy-ry*np.sin(t))**2)<width**2 for t in a])
    result={}
    for name,mask in masks.items():
        contours,_=cv2.findContours(mask.astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        contour=max(contours,key=cv2.contourArea)
        p=cv2.approxPolyDP(contour,1.1,True)[:,0,:].astype(float)
        result[name]=(p/800*2.4-1.2)
    return result


def raised_polygon(points, height=.10):
    """Ear-clipped watertight extrusion; polygon coordinates and height in mm."""
    p=np.asarray(points)
    signed=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])
    if signed<0:p=p[::-1]
    def cross(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    remaining=list(range(len(p))); triangles=[]
    while len(remaining)>3:
        for j,v in enumerate(remaining):
            u,w=remaining[j-1],remaining[(j+1)%len(remaining)]
            if cross(p[u],p[v],p[w])<=1e-10:continue
            inside=any(cross(p[u],p[v],p[k])>=-1e-10 and
                       cross(p[v],p[w],p[k])>=-1e-10 and
                       cross(p[w],p[u],p[k])>=-1e-10
                       for k in remaining if k not in (u,v,w))
            if inside:continue
            triangles.append([u,v,w]);remaining.pop(j);break
        else:raise RuntimeError('Non-simple embryo outline')
    triangles.append(remaining)
    n=len(p)
    vertices=np.vstack((np.column_stack((p,np.zeros(n))),np.column_stack((p,np.full(n,height)))))*.001
    faces=[]
    for a,b,c in triangles:faces.extend([[c,b,a],[a+n,b+n,c+n]])
    for a in range(n):
        b=(a+1)%n
        faces.extend([[a,b,b+n],[a,b+n,a+n]])
    return trimesh.Trimesh(vertices,faces,process=True)


def ring(points, width, height, omit=()):
    """Raised cell walls/coat, with an actual gap when an edge is omitted."""
    vertices, faces = [], []
    p = np.asarray(points)
    for i, a in enumerate(p):
        if i in omit:
            continue
        b = p[(i+1) % len(p)]
        d = b-a
        normal = np.array([-d[1], d[0]])/np.linalg.norm(d)*width/2
        j = len(vertices)
        vertices.extend([[*(a+normal),0], [*(a-normal),0], [*(b-normal),0], [*(b+normal),0],
                         [*a,height], [*b,height]])
        faces.extend([[j,j+1,j+4], [j+1,j+2,j+5], [j+1,j+5,j+4],
                      [j+2,j+3,j+5], [j+3,j,j+4], [j+3,j+4,j+5]])
    return trimesh.Trimesh(vertices, faces, process=False)


def build():
    for name, poly in embryos().items():
        raised_polygon(poly).export(ROOT / f'embryo_{name}.glb')
    a = np.linspace(0, 2*np.pi, 128, endpoint=False)
    p = np.column_stack((.0019*np.cos(a),.0013*np.sin(a)))
    ring(p, .000022, .000025).export(ROOT/'inner_coat.glb')
    ring(p, .000022, .000025, omit=tuple(range(8,16))+tuple(range(49,56))+tuple(range(88,96))).export(ROOT/'inner_coat_broken.glb')
    mesh = trimesh.creation.icosphere(subdivisions=3, radius=1.)
    mesh.apply_scale([.0021,.00148,.00038])
    mesh.apply_translation([0,0,.00038])
    mesh.export(ROOT/'seed_envelope.glb')
    rng=np.random.default_rng(64445)
    hairs=[]
    for i in range(220):
        r,a=np.sqrt(rng.uniform(.03,.96)),rng.uniform(0,2*np.pi)
        x,y=.0021*r*np.cos(a),.00148*r*np.sin(a)
        surface_z=.00038*(1+np.sqrt(1-r*r))
        normal=np.array([x/.0021**2,y/.00148**2,(surface_z-.00038)/.00038**2])
        normal/=np.linalg.norm(normal)
        hair=trimesh.creation.cone(radius=rng.uniform(.000003,.000006),height=rng.uniform(.00005,.00013),sections=5)
        hair.apply_transform(trimesh.geometry.align_vectors([0,0,1],normal))
        hair.apply_translation([x,y,surface_z])
        hairs.append(hair)
    trimesh.util.concatenate(hairs).export(ROOT/'seed_hairs.glb')


if __name__ == '__main__':
    build()
