"""Original metre-scale biological specimen assets. CL project, CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh


def spheroid():
    m = trimesh.creation.icosphere(subdivisions=3, radius=0.00015)
    p = m.vertices / 0.00015
    r = 1 + .035*np.sin(7*p[:,0]+3*p[:,1])*np.cos(5*p[:,2]-p[:,1])
    m.vertices *= r[:,None]
    m.vertices[:,2] -= m.bounds[0,2]
    return m


def tissue():
    # An actual closed, softly undulating 2 x 1 x 0.2 mm tissue section.
    nx, ny = 32, 10
    xx, yy = np.meshgrid(np.linspace(-.001,.001,nx),np.linspace(-.0005,.0005,ny))
    ripple = .000008*np.sin(xx*21000)*np.cos(yy*17000)
    top = np.c_[xx.ravel(), yy.ravel(), (.0002+ripple).ravel()]
    bottom = np.c_[xx.ravel(), yy.ravel(), np.zeros(xx.size)]
    vertices=np.r_[bottom,top]
    faces=[]; n=xx.size
    for j in range(ny-1):
        for i in range(nx-1):
            a=j*nx+i;b=a+1;c=a+nx;d=c+1
            faces += [[a,c,b],[b,c,d],[n+a,n+b,n+c],[n+b,n+d,n+c]]
    edge=list(range(nx))+[j*nx+nx-1 for j in range(1,ny)]+list(range(n-2,n-nx-1,-1))+[j*nx for j in range(ny-2,0,-1)]
    for a,b in zip(edge,edge[1:]+edge[:1]): faces += [[a,b,n+a],[b,n+b,n+a]]
    return trimesh.Trimesh(vertices,faces,process=True)


if __name__ == '__main__':
    root=Path(__file__).parent
    spheroid().export(root/'spheroid.glb')
    tissue().export(root/'tissue_section.glb')
