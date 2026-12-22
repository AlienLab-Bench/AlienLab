"""Original CC0 unit-radius BZ wavefront mesh; scaled to metres by the scene."""
from pathlib import Path
from alienlab.kit import lathe_mesh

if __name__ == '__main__':
    mesh = lathe_mesh([(.92,0), (1,0), (1,.001), (.92,.001)], segments=192)
    mesh.export(Path(__file__).with_name('front_annulus.glb'))
