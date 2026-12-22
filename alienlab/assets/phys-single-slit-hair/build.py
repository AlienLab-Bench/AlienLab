"""CL-original optical hardware, metres/z-up. Released under CC0-1.0."""
from pathlib import Path
import math
import json
import struct
import numpy as np
import trimesh


def ring():
    n=96; verts=[]
    for x,r in [(-.006,.043),(.006,.043),(-.006,.029),(.006,.029)]:
        for k in range(n):
            a=2*math.pi*k/n; verts.append([x,r*math.cos(a),r*math.sin(a)])
    faces=[]
    for a,b in [(0,1),(2,3),(0,2),(1,3)]:
        for k in range(n):
            j=(k+1)%n
            faces.extend([[a*n+k,a*n+j,b*n+j],[a*n+k,b*n+j,b*n+k]])
    m=trimesh.Trimesh(verts,faces,process=True);m.fix_normals();return m


if __name__=='__main__':
    root=Path(__file__).resolve().parent
    mesh=ring()
    # SAPIEN's ray-tracing denoiser consumes the imported vertex normals.
    # Trimesh's default GLB export can omit them unless explicitly requested.
    assert np.isfinite(mesh.vertex_normals).all()
    destination=root/'rotation_ring.glb'
    mesh.export(destination,include_normals=True)
    data=destination.read_bytes()
    length,_=struct.unpack_from('<II',data,12)
    gltf=json.loads(data[20:20+length])
    assert all('NORMAL' in primitive['attributes']
               for model in gltf['meshes'] for primitive in model['primitives'])
