"""Images and recordings. They keep the scene snapshot and render when first needed."""
from copy import deepcopy
from numbers import Integral, Real
import time
import cv2
import numpy as np
from PIL import Image
from .composite import render_sheet, render_strobe, sheet_layout, sheet_regions

FULL = (0, 0, 1024, 768)


def source_suffix(source):
    if isinstance(source, list):
        source = ", ".join(item for item in source if item is not None)
    return f", from {source}" if source else ""


def sub_box(box, size, x0, y0, x1, y1):
    """Scene box under pixels (x0, y0)-(x1, y1), widened to the image aspect ratio."""
    width, height = size
    if not (all(isinstance(v, Real) for v in (x0, y0, x1, y1))
            and 0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
        raise ValueError("Box must lie inside the image, in pixels, with x0 < x1 and y0 < y1.")
    w, h = x1 - x0, y1 - y0
    w, h = max(w, h * width / height), max(h, w * height / width)
    x0 = min(max((x0 + x1 - w) / 2, 0), width - w)
    y0 = min(max((y0 + y1 - h) / 2, 0), height - h)
    sx, sy = (box[2] - box[0]) / width, (box[3] - box[1]) / height
    return (box[0] + x0 * sx, box[1] + y0 * sy, box[0] + (x0 + w) * sx, box[1] + (y0 + h) * sy)


def camera_finish(array, seed, image_index):
    # slight blur and sensor noise, reproducible per image
    blurred = cv2.GaussianBlur(array, (3, 3), 0.35)
    rng = np.random.default_rng(np.random.SeedSequence([seed, image_index]))
    noise = rng.integers(-2, 3, size=blurred.shape[:2], dtype=np.int16)
    return np.clip(blurred + noise[:, :, None], 0, 255).astype(np.uint8)


class Img:
    def __init__(self, render, snap, view="side", box=None, size=(1024, 768), copy=True, *, source_experiment=None):
        self._source_experiment = source_experiment
        self._measurement_visible = True
        self._render = render
        self._snap = deepcopy(snap) if copy else snap
        self._view = view
        if render is render_sheet and box is None:
            _, _, size = sheet_layout(len(snap['frames']))
            box = (0, 0, *size)
        self._box = box or FULL
        self._size = size
        self._times = None
        if render is render_sheet:
            frames = snap["frames"]
            visible = [frames[i] for i, _, _ in sheet_regions(len(frames), self._box, size)]
            self._times = [frame["time"] for frame in visible] if all("time" in f for f in visible) else None
            if visible and "producer" in visible[0]:
                sources = list(dict.fromkeys(frame["producer"] for frame in visible))
                self._source_experiment = sources[0] if len(sources) == 1 else sources
        self._lab = None
        self._id = None
        self._index = None
        self._path = None
        self._array = None

    def _bind(self, lab, index=None):
        self._lab = lab
        self._index = lab._next_image_index() if index is None else index
        return self

    def _pixels(self):
        if self._array is None:
            start = time.perf_counter()
            raw = self._render(self._snap, self._view, self._box, self._size)
            self._array = camera_finish(raw, self._lab._env.world.seed, self._index)
            if self._render not in (render_sheet, render_strobe):
                self._lab.render_times.append(time.perf_counter() - start)
        return self._array.copy()

    def _save(self):
        self._path = self._lab.log_dir / "images" / f"img_{self._id:04d}.png"
        temp = self._path.with_suffix(".tmp")
        Image.fromarray(self._pixels()).save(temp, format="PNG", compress_level=1)
        temp.replace(self._path)

    def zoom(self, x0, y0, x1, y1):
        def cropped():
            box = sub_box(self._box, self._size, x0, y0, x1, y1)
            crop = Img(self._render, self._snap, self._view, box, self._size,
                       copy=False, source_experiment=self._source_experiment)
            crop._measurement_visible = self._measurement_visible
            points_for = getattr(self._lab._env, "evidence_points", None)
            if crop._measurement_visible and self._source_experiment is not None and points_for is not None:
                points = points_for(self._snap, self._view)
                if points is not None:
                    crop._measurement_visible = any(box[0] <= x <= box[2] and box[1] <= y <= box[3]
                                                    for x, y in points)
            return crop
        return self._lab._image_action("image.zoom", [x0, y0, x1, y1], cropped, self._id)

    def __repr__(self):
        return (f"Img img_{self._id:04d}: {self._view} {self._size[0]}x{self._size[1]}"
                f"{source_suffix(self._source_experiment)}")


class Clip:
    def __init__(self, render, snapshots, times, view="side", *, source_experiment=None, frame_sources=None,
                 strobe_readout=False, bright_traces=False):
        self._strobe_readout = strobe_readout
        self._bright_traces = bright_traces
        self._frame_sources = frame_sources
        self._source_experiment = source_experiment
        self._render = render
        self._snapshots = deepcopy(snapshots)
        self.times = tuple(float(t) for t in times)
        self._view = view
        self._lab = None
        self._id = None

    def _bind(self, lab):
        self._lab = lab
        # reserve an index for every frame so noise does not depend on access order
        self._indices = [lab._next_image_index() for _ in self.times]
        return self

    def __len__(self):
        return len(self.times)

    def _image(self, i):
        if not isinstance(i, Integral) or not 0 <= i < len(self):
            raise ValueError("Frame index is outside the recording.")
        return Img(self._render, self._snapshots[i], self._view, copy=False,
                   source_experiment=self._sources([i]))._bind(self._lab, self._indices[i])

    def frame(self, i):
        return self._lab._image_action("clip.frame", [i], lambda: self._image(i), self._id)

    def _sources(self, indices):
        if self._frame_sources is None:
            return self._source_experiment
        sources = list(dict.fromkeys(self._frame_sources[i] for i in indices))
        return sources[0] if len(sources) == 1 else sources

    def _entries(self, indices, box=FULL):
        return [{"render": self._render, "snap": self._snapshots[i], "view": self._view,
                 "time": self.times[i], "index": int(i), "box": box,
                 "producer": self._source_experiment if self._frame_sources is None else self._frame_sources[i]}
                for i in indices]

    def sheet(self, n=12, box=None, indices=None):
        def make():
            if not isinstance(n, Integral) or not 1 <= n <= 12:
                raise ValueError("A contact sheet must contain 1 to 12 frames.")
            frame_box = FULL if box is None else sub_box(FULL, (1024, 768), *box)
            selected = np.linspace(0, len(self) - 1, min(n, len(self)), dtype=int) if indices is None else indices
            if not 1 <= len(selected) <= 12 or any(not isinstance(i, Integral) or not 0 <= i < len(self) for i in selected):
                raise ValueError("Choose 1 to 12 valid frame indices.")
            return Img(render_sheet, {"frames": self._entries(selected, frame_box)}, "sheet", copy=False,
                       source_experiment=self._sources(selected))
        return self._lab._image_action("clip.sheet", [n, box, indices], make, self._id)

    def strobe(self, i0=0, i1=None, step=1, box=None):
        def make():
            end = len(self) if i1 is None else i1
            if not (isinstance(i0, Integral) and isinstance(end, Integral) and isinstance(step, Integral)
                    and 0 <= i0 < end <= len(self) and step > 0):
                raise ValueError("Use 0 <= i0 < i1 <= frame count and a positive integer step.")
            scene_box = FULL if box is None else sub_box(FULL, (1024, 768), *box)
            frames = self._entries(range(i0, end, step))
            if self._strobe_readout:
                last = frames[-1]["snap"]
                for frame in frames:
                    frame["snap"] = frame["snap"] | {"readout": last}
            interval = step * (self.times[1] - self.times[0]) if len(self) > 1 else 0
            return Img(render_strobe, {"frames": frames, "interval": interval, "bright": self._bright_traces}, "strobe", scene_box, copy=False,
                       source_experiment=self._sources(range(i0, end, step)))
        return self._lab._image_action("clip.strobe", [i0, i1, step, box], make, self._id)

    def __repr__(self):
        return f"Clip({len(self)} frames, {self.times[0]:.6g} to {self.times[-1]:.6g} s)"
