"""CL original plant inspection meshes; CC0-1.0, metre units, z up."""
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location
import numpy as np
import trimesh

spec=spec_from_file_location('cutting_geometry',Path(__file__).resolve().parents[3]/
    'labs/biology/bio-cutting-regeneration/geometry.py')
geometry=module_from_spec(spec)
spec.loader.exec_module(geometry)


def root(curved=False):
    # Reference specimens use the same separate length/diameter construction
    # as the live mesh. Runtime recomputes vertices instead of scaling this GLB.
    vertices,normals=geometry.root_vertices(.04,.002,bend=.06 if curved else 0.)
    return trimesh.Trimesh(vertices,geometry.ROOT_FACES,vertex_normals=normals,process=False)


def leaf():
    vertices=[]
    uv=[]
    for t in np.linspace(0,1,21):
        width=.012*np.sin(np.pi*t)**.8
        for u in (-1,0,1):
            vertices.append([.042*t,width*u,.0028*np.sin(np.pi*t)*(1-.6*abs(u))])
            uv.append([t,(u+1)/2])
    faces=[]
    for i in range(20):
        for j in range(2):
            a=3*i+j;faces.extend([[a,a+4,a+1],[a,a+3,a+4]])
    mesh=trimesh.Trimesh(vertices,faces,process=False)
    mesh.visual=trimesh.visual.TextureVisuals(uv=np.array(uv))
    return mesh


def leaf_surface(path, color):
    """Veins and small surface variation painted on the physical leaf mesh."""
    import cairo
    surface=cairo.ImageSurface(cairo.FORMAT_ARGB32,512,256)
    ctx=cairo.Context(surface)
    color=np.array(color)
    color=np.where(color<=.0031308,12.92*color,1.055*color**(1/2.4)-.055)
    ctx.set_source_rgb(*(color*.93));ctx.paint()
    rng=np.random.default_rng(719)
    for _ in range(2400):
        x,y=rng.uniform(0,512),rng.uniform(0,256)
        shade=rng.uniform(.88,.98)
        ctx.set_source_rgba(*(color*shade),.4)
        ctx.arc(x,y,rng.uniform(.4,1.7),0,2*np.pi);ctx.fill()
    ctx.set_source_rgb(*color);ctx.set_line_width(2.5)
    ctx.move_to(0,128);ctx.curve_to(180,126,380,130,512,128);ctx.stroke()
    ctx.set_line_width(1.4)
    for x in range(45,470,43):
        for sign in (-1,1):
            ctx.move_to(x,128)
            ctx.curve_to(x+16,128+sign*36,x+27,128+sign*86,x+51,128+sign*124)
            ctx.stroke()
    surface.write_to_png(str(path))


if __name__=='__main__':
    folder=Path(__file__).parent
    root().export(folder/'root.glb')
    root(True).export(folder/'root_curved.glb')
    leaf().export(folder/'leaf.glb')
    leaf_surface(folder/'leaf_surface.png',(.055,.26,.018))
    leaf_surface(folder/'leaf_young_surface.png',(.15,.40,.025))
