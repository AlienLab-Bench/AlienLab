"""Original metre-scale tank and printed angular ring; CC0-1.0."""
from pathlib import Path
import math
import numpy as np
import trimesh
from PIL import Image
from alienlab.kit import lathe_mesh, canvas, rgb, label

ROOT = Path(__file__).resolve().parent


def build():
    tank = lathe_mesh([(0,0),(.22,0),(.22,.15),(.217,.15),(.217,.004),(0,.004)],segments=128)
    tank.export(ROOT/'tank.glb')
    ring = trimesh.creation.annulus(r_min=.224,r_max=.29,height=.004,sections=160)
    # Planar UVs place the printed scale on the real annular plate.
    ring.visual = trimesh.visual.TextureVisuals(uv=np.column_stack((ring.vertices[:,0]/.58+.5,
                                                                  .5+ring.vertices[:,1]/.58)))
    ring.export(ROOT/'degree_ring.glb')
    surface,c = canvas((0,0,1600,1600),(1600,1600))
    c.set_source_rgb(.91,.92,.86);c.paint()
    scale=1600/.58
    for d in range(360):
        a=math.radians(d)
        r0=.228; r1=.242 if d%10==0 else .237 if d%5==0 else .233
        c.set_source_rgb(.07,.10,.10);c.set_line_width(2 if d%10==0 else 1.2)
        c.move_to(800+scale*r0*math.cos(a),800-scale*r0*math.sin(a))
        c.line_to(800+scale*r1*math.cos(a),800-scale*r1*math.sin(a));c.stroke()
        if d%10==0:
            x=800+scale*.256*math.cos(a);y=800-scale*.256*math.sin(a)
            text=str(d); ext=c.text_extents(text)
            label(c,text,x-len(text)*10,y+11,34,bold=True)
    Image.fromarray(rgb(surface)).save(ROOT/'degree_ring.png')


if __name__=='__main__':
    build()
