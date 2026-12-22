"""SAPIEN ray-tracing helpers. World coordinates are metres, z up. The camera looks along local +x with +y left."""
import math
from pathlib import Path
import numpy as np

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def look_at(eye, target, up=(0, 0, 1)):
    """Return a SAPIEN pose. Eye and target are in metres, and up is a world direction."""
    import sapien
    from transforms3d.quaternions import mat2quat
    forward = np.asarray(target, float) - eye
    forward /= np.linalg.norm(forward)
    left = np.cross(up, forward)
    left /= np.linalg.norm(left)
    return sapien.Pose(eye, mat2quat(np.column_stack((forward, left, np.cross(forward, left)))))


def material(kind='plastic', color=None, *, roughness=None, metallic=None):
    """Create a PBR material with linear RGB color and optional transmission."""
    import sapien
    presets = {
        'glass': ((0.98, 0.99, 1), .04, 0, 1, 1.50),
        'liquid': ((0.95, 0.98, 1), .05, 0, .92, 1.333),
        'metal': ((.63, .66, .68), .24, .85, 0, 1.5),
        'brass': ((.65, .43, .14), .25, .85, 0, 1.5),
        'wood': ((.42, .24, .11), .55, 0, 0, 1.5),
        'plastic': ((.72, .74, .70), .48, 0, 0, 1.5),
        'paper': ((.88, .88, .82), .9, 0, 0, 1.5),
        'agar': ((.93, .79, .48), .25, 0, .55, 1.34),
        'wall': ((.70, .73, .71), .95, 0, 0, 1.5),
    }
    c, r, m, t, i = presets[kind]
    return sapien.render.RenderMaterial(base_color=[*(c if color is None else color), 1],
        roughness=r if roughness is None else roughness,
        metallic=m if metallic is None else metallic, transmission=t, ior=i, specular=.4)


def pbr_material(name):
    """Load a CC0 color, roughness and normal texture set."""
    import sapien
    folder = ASSETS / 'textures' / name
    mat = material('paper', (1, 1, 1), roughness=1)
    mat.base_color_texture = sapien.render.RenderTexture2D(str(folder / 'diff.jpg'), mipmap_levels=5)
    mat.roughness_texture = sapien.render.RenderTexture2D(str(folder / 'rough.jpg'), srgb=False)
    mat.normal_texture = sapien.render.RenderTexture2D(str(folder / 'nor_gl.jpg'), srgb=False)
    return mat


def lathe_mesh(profile, segments=96):
    """Revolve a profile of (radius, height) in metres about +z. Include both wall surfaces for an open vessel."""
    import trimesh
    return trimesh.creation.revolve(np.asarray(profile, float), sections=segments)


def vessel_mesh(kind, radius=None, height=None, wall=.0015):
    """Return a hollow vessel in metres with its base at z=0 and its opening on +z."""
    r0, h0 = {'beaker': (.035, .095), 'flask': (.043, .14),
              'test_tube': (.008, .15), 'burette': (.007, .55),
              'petri': (.045, .015), 'cylinder': (.018, .25)}[kind]
    r, h = radius or r0, height or h0
    if kind == 'flask':
        outer = [(r, 0), (r, .025*h), (r*.98, h*.12), (r*.33, h*.72), (r*.33, h)]
    elif kind == 'test_tube':
        outer = [(r*math.sin(a), r*(1-math.cos(a))) for a in np.linspace(0, math.pi/2, 13)]
        outer += [(r, h)]
    else:
        outer = [(r, 0), (r, h)]
    inner = [(max(0, x-wall), max(wall, z)) for x, z in reversed(outer)]
    return lathe_mesh([(0, 0), *outer, *inner, (0, wall)])


class Segment:
    """A cylindrical segment between two points in metres. Update its pose and replace geometry only when its length changes."""
    def __init__(self, scene, start, end, radius, mat, name='rod'):
        import sapien
        self.scene, self.radius, self.material = scene, radius, mat
        self.entity = sapien.Entity()
        self.entity.name = name
        scene.add_entity(self.entity)
        self.body = None
        self.length = None
        self.update(start, end)

    def update(self, start, end):
        import sapien
        start, end = np.asarray(start, float), np.asarray(end, float)
        length = float(np.linalg.norm(end-start))
        if self.length is None or abs(length-self.length) > 1e-7:
            if self.body is not None:
                self.entity.remove_component(self.body)
            self.body = sapien.render.RenderBodyComponent()
            self.body.attach(sapien.render.RenderShapeCylinder(self.radius, length/2, self.material))
            self.entity.add_component(self.body)
            self.length = length
        direction = (end-start)/length
        up = (0, 1, 0) if abs(direction[2]) > .99 else (0, 0, 1)
        self.entity.pose = look_at((start+end)/2, end, up)


class Scene3D:
    """A persistent ray-traced scene. Named views specify eye, target and vertical field of view. Crops change camera intrinsics."""
    def __init__(self, *, spp=16):
        import sapien
        sapien.render.set_camera_shader_dir('rt')
        sapien.render.set_ray_tracing_samples_per_pixel(spp)
        sapien.render.set_ray_tracing_path_depth(6)
        sapien.render.set_ray_tracing_denoiser('optix')
        self.scene = sapien.Scene()
        self.views = {}
        self.cameras = {}
        self.frame_times = []

    def box(self, center, half_size, mat, name='box'):
        """Add an axis-aligned box using a center and half extents in metres."""
        import sapien
        return self._shape(sapien.render.RenderShapeBox(half_size, mat), center, name)

    def sphere(self, center, radius, mat, name='sphere'):
        """Add a sphere with its center and radius in metres."""
        import sapien
        return self._shape(sapien.render.RenderShapeSphere(radius, mat), center, name)

    def _shape(self, shape, center, name):
        import sapien
        entity = sapien.Entity()
        entity.name = name
        body = sapien.render.RenderBodyComponent()
        body.attach(shape)
        entity.add_component(body)
        entity.pose = sapien.Pose(center)
        self.scene.add_entity(entity)
        return entity

    def mesh(self, mesh, mat, center=(0, 0, 0), name='mesh'):
        """Upload a trimesh in metres, z up, without a temporary model file."""
        import sapien
        uv = getattr(mesh.visual, 'uv', np.zeros((len(mesh.vertices), 2)))
        shape = sapien.render.RenderShapeTriangleMesh(np.asarray(mesh.vertices, np.float32),
            np.asarray(mesh.faces, np.uint32), np.asarray(mesh.vertex_normals, np.float32),
            np.asarray(uv, np.float32), mat)
        return self._shape(shape, center, name)

    def asset(self, path, center=(0, 0, 0), mat=None, name='asset'):
        """Load a package asset in metres, z up, optionally overriding its material."""
        import sapien
        builder = self.scene.create_actor_builder()
        builder.add_visual_from_file(str(ASSETS / path), material=mat)
        actor = builder.build_static(name=name)
        actor.pose = sapien.Pose(center)
        return actor

    def rod(self, start, end, radius, mat, name='rod'):
        """Add a cylindrical segment that can be moved by calling update(start, end)."""
        return Segment(self.scene, start, end, radius, mat, name)

    def plane(self, center, width, height, mat, *, right=(1, 0, 0), up=(0, 0, 1), repeat=(1, 1), name='plane'):
        """Add a textured plane in metres. Use perpendicular right and up vectors to orient it."""
        import sapien
        r, u = np.asarray(right)*width/2, np.asarray(up)*height/2
        vertices = np.array([-r-u, r-u, r+u, -r+u], np.float32)
        normals = np.tile(np.cross(right, up), (4, 1)).astype(np.float32)
        uv = np.array([(0, repeat[1]), (repeat[0], repeat[1]), (repeat[0], 0), (0, 0)], np.float32)
        shape = sapien.render.RenderShapeTriangleMesh(vertices, np.array([[0,1,2],[0,2,3]],np.uint32), normals, uv, mat)
        return self._shape(shape, center, name)

    def texture_plane(self, pixels, center, width, height, **kwargs):
        """Add an RGB or RGBA texture to a plane in the 3D scene."""
        import sapien
        mat = material('paper', (1, 1, 1))
        rgba = np.dstack((pixels, np.full(pixels.shape[:2], 255, np.uint8))) if pixels.shape[2] == 3 else pixels
        mat.base_color_texture = sapien.render.RenderTexture2D(np.ascontiguousarray(rgba), 'R8G8B8A8Unorm', srgb=True)
        return self.plane(center, width, height, mat, **kwargs)

    def area_light(self, center, target, color=(3, 3, 3), size=(1, 1)):
        """Add an area light aimed at target. Coordinates and dimensions are in metres."""
        direction = np.asarray(target)-center
        up = (0,1,0) if abs(direction[2]) > .99*np.linalg.norm(direction) else (0,0,1)
        return self.scene.add_area_light_for_ray_tracing(look_at(center, target, up), color, size[0]/2, size[1]/2)

    def lighting(self, preset='lab'):
        """Set up laboratory or bench area lighting."""
        self.scene.set_ambient_light([.06, .06, .06])
        strength = 12 if preset == 'lab' else 16
        self.area_light((-.8,-1,3.3), (0,0,1), (strength,strength,strength*.94), (2.0,1.2))
        self.area_light((2,-.2,2.5), (0,0,1.4), (7.2,7.6,8.4), (1.2,1.5))

    def room(self, width=6, depth=5, height=3.6):
        """Build the floor, three walls, skirting and ceiling panels in metres."""
        self.plane((0,0,-.005), width, depth, pbr_material('floor_tiles_06'),
                   right=(1,0,0), up=(0,1,0), repeat=(width/3,depth/3))
        wall = material('wall', (.71,.74,.73))
        self.box((0,depth/2,height/2),(width/2,.04,height/2),wall)
        self.plane((0,depth/2-.041,height/2),width,height,pbr_material('painted_plaster_wall'),repeat=(width/2,height/2))
        for x in (-width/2,width/2):
            self.box((x,0,height/2),(.04,depth/2,height/2),wall)
        trim=material('plastic',(.35,.39,.38))
        self.box((0,depth/2-.05,.06),(width/2,.02,.06),trim)
        for x in (-1.2,1.2):
            self.box((x,0,height-.05),(.5,.8,.025),material('paper'))

    def bench(self, center=(0, .25, 0), width=2.4, depth=1, height=.85):
        """Build a workbench at its bottom center and return the height of its top."""
        x,y,z = center
        frame=material('metal',(.16,.19,.18),roughness=.4)
        wood=material('wood',(.32,.20,.11))
        self.box((x,y,z+height-.035),(width/2,depth/2,.035),wood)
        self.plane((x,y,z+height+.0001),width,depth,pbr_material('wood_table_001'),
                   right=(1,0,0),up=(0,1,0),repeat=(width/.4,depth/.4))
        for dx in (-width/2+.10,width/2-.10):
            for dy in (-depth/2+.10,depth/2-.10):
                self.box((x+dx,y+dy,z+(height-.07)/2),(.025,.025,(height-.07)/2),frame)
        self.box((x,y,z+height-.13),(width/2-.05,.025,.055),frame)
        return z+height

    def laboratory(self):
        """Build the common room and return the primary bench height of 0.85 m."""
        self.room()
        self.lighting()
        top = self.bench()
        paint = material('plastic', (.56,.64,.61))
        metal = material('metal')
        for x in (-2.2,-1.45,1.45):
            self.asset('models/lab_cabinet.glb',(x,1.95,0),paint)
        self.asset('models/sink_cabinet.glb',(2.2,1.95,0),paint)
        self.asset('models/shelf_cabinet.glb',(-2.15,2.12,1.2),paint)
        # Leave the central wall clear and place the reagent rack to the right.
        for z in (1.45,1.9):
            self.box((1.55,2.2,z),(.48,.18,.018),material('wood'))
            for i in range(5):
                x=1.22+i*.16
                self.mesh(vessel_mesh('test_tube',radius=.025,height=.13),
                          material('glass',(.55,.30,.10)),(x,2.20,z+.02))
                self.box((x,2.2,z+.16),(.025,.025,.012),material('plastic',(.2,.2,.18)))
        # Build the hood with its base, sliding sash, baffle and exhaust.
        white=material('plastic',(.76,.78,.74))
        for x in (-.95,.05):
            self.box((x,2.05,1.45),(.035,.35,.53),white)
        self.box((-.45,2.36,1.45),(.5,.04,.53),white)
        self.box((-.45,2.05,1.98),(.54,.36,.07),white)
        self.box((-.45,2.05,.94),(.54,.36,.035),material('plastic',(.23,.25,.24)))
        self.box((-.45,2.06,.47),(.51,.33,.43),white)
        for x in (-.70,-.20):
            self.box((x,1.716,.48),(.242,.012,.38),paint)
            self.rod((x+.17,1.69,.50),(x+.17,1.69,.66),.008,metal)
        rail=material('metal',(.22,.25,.24),roughness=.35)
        for x in (-.93,.03):
            self.box((x,1.68,1.45),(.025,.025,.48),rail)
        # Leave the glass sash halfway open.
        self.box((-.45,1.655,1.63),(.455,.005,.285),material('glass',(.88,.96,.95)))
        for x in (-.905,.005):
            self.box((x,1.65,1.63),(.012,.012,.30),metal)
        self.box((-.45,1.65,1.925),(.465,.012,.012),metal)
        self.box((-.45,1.635,1.34),(.475,.025,.025),rail)
        self.rod((-.66,1.59,1.34),(-.24,1.59,1.34),.012,metal)
        # Add baffles, exhaust slots and a light strip inside the hood.
        self.box((-.45,2.27,1.43),(.43,.012,.43),material('plastic',(.62,.67,.65)))
        for z in (1.06,1.78):
            self.box((-.45,2.255,z),(.39,.003,.012),rail)
        lamp=material('paper',(.90,.92,.85))
        lamp.emission=[1.4,1.4,1.25,1]
        self.box((-.45,1.96,1.90),(.35,.09,.008),lamp)
        # Place the controls on the hood model.
        from .style import canvas, rgb, label
        surface,ctx=canvas((0,0,512,64),(512,64))
        ctx.set_source_rgb(.14,.20,.19);ctx.paint()
        label(ctx,'FUME HOOD',18,43,32,'paper',bold=True)
        self.texture_plane(rgb(surface),(-.45,1.689,1.98),.50,.062)
        for x,color in ((-.05,(.12,.48,.18)),(-.14,(.40,.14,.10))):
            self.sphere((x,1.675,1.98),.012,material('plastic',color))
        self.rod((-.45,2.1,2.05),(-.45,2.1,3.5),.12,white)
        # Build the left window with transmissive glass and soft exterior light.
        self.box((-2.94,.5,2),(.018,.9,.65),material('paper',(.92,.95,.99)))
        for y in (-.4,.5,1.4):
            self.box((-2.9,y,2),(.025,.025,.65),white)
        for z in (1.35,2.65):
            self.box((-2.9,.5,z),(.025,.92,.025),white)
        self.area_light((-2.85,.5,2), (0,.25,1.5), (6,6.4,7.2),(1.3,1.6))
        return top

    def view(self, name, eye, target, fovy=40):
        """Set a named view with eye and target in metres and vertical field of view in degrees."""
        self.views[name] = (eye, target, fovy)

    def render(self, view='side', box=None, size=(1024,768)):
        """Render the current scene to RGB uint8. The crop changes camera intrinsics."""
        import time
        eye, target, fovy = self.views[view]
        if size not in self.cameras:
            self.cameras[size] = self.scene.add_camera('camera', *size, math.radians(fovy), .005, 30)
        camera = self.cameras[size]
        camera.entity.pose = look_at(eye,target)
        x0,y0,x1,y1 = box or (0,0,1024,768)
        f = 384/math.tan(math.radians(fovy)/2)
        sx,sy = size[0]/(x1-x0),size[1]/(y1-y0)
        camera.set_perspective_parameters(.005,30,f*sx,f*sy,(512-x0)*sx,(384-y0)*sy,0)
        start = time.perf_counter()
        self.scene.update_render()
        camera.take_picture()
        pixels = (np.clip(camera.get_picture('Color')[...,:3],0,1)*255).astype(np.uint8)
        self.frame_times.append(time.perf_counter()-start)
        return pixels

