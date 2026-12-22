"""Contact sheets and strobe images built from rendered frames."""
import math
import numpy as np

FULL = (0, 0, 1024, 768)


def sheet_layout(count):
    """(cols, rows, pixel size) of a full grid of 4:3 tiles; 12 frames -> 4 x 3, 1024 x 576."""
    rows = max(r for r in range(1, math.isqrt(count) + 1) if count % r == 0)
    cols = count // rows
    tile_width = max(256, 1024 // cols // 4 * 4)
    return cols, rows, (cols * tile_width, rows * tile_width * 3 // 4)


def sheet_regions(count, box, size):
    """Visible tile indices, bounds within each tile, and destination pixel bounds."""
    cols, rows, extent = sheet_layout(count)
    tw, th = extent[0] / cols, extent[1] / rows
    sx, sy = size[0]/(box[2]-box[0]), size[1]/(box[3]-box[1])
    for i in range(count):
        x,y = (i%cols)*tw, (i//cols)*th
        l,t,r,b = max(x,box[0]),max(y,box[1]),min(x+tw,box[2]),min(y+th,box[3])
        if l >= r or t >= b:
            continue
        px0,py0,px1,py1 = round((l-box[0])*sx),round((t-box[1])*sy),round((r-box[0])*sx),round((b-box[1])*sy)
        if px0 == px1 or py0 == py1:
            continue
        yield i, ((l-x)/tw, (t-y)/th, (r-x)/tw, (b-y)/th), (px0, py0, px1, py1)


def render_sheet(snap, view='sheet', box=None, size=(1024, 768)):
    # a zoomed sheet re-renders the visible part of each source frame
    frames = snap['frames']
    if box is None:
        _, _, size = sheet_layout(len(frames))
        box = (0, 0, *size)
    result = np.zeros((size[1], size[0], 3), np.uint8)
    for i, (l, t, r, b), (px0, py0, px1, py1) in sheet_regions(len(frames), box, size):
        frame = frames[i]
        a,c,d,e = frame.get('box',FULL)
        source = (a+l*(d-a),c+t*(e-c),a+r*(d-a),c+b*(e-c))
        result[py0:py1,px0:px1] = frame['render'](frame['snap'],frame['view'],source,(px1-px0,py1-py0))
    return result


def render_strobe(snap, view='strobe', box=None, size=(1024,768)):
    blend = np.maximum if snap.get("bright") else np.minimum
    frames = snap['frames']
    result = frames[0]['render'](frames[0]['snap'],frames[0]['view'],box,size)
    for frame in frames[1:]:
        blend(result,frame['render'](frame['snap'],frame['view'],box,size),out=result)
    return result
