"""Shared Cairo drawing vocabulary. Coordinates use a 1024 x 768 canvas."""
import math
import cairo
import cv2
import numpy as np

PALETTE = {
    "paper": (0.94, 0.95, 0.92), "ink": (0.16, 0.22, 0.25),
    "muted": (0.43, 0.50, 0.51), "bench": (0.76, 0.82, 0.80),
    "teal": (0.12, 0.48, 0.47), "orange": (0.87, 0.42, 0.20),
    "blue": (0.12, 0.36, 0.78), "glass": (0.60, 0.79, 0.82),
}


def canvas(box=None, size=(1024, 768)):
    box = box or (0, 0, 1024, 768)
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, *size)
    ctx = cairo.Context(surface)
    ctx.scale(size[0] / (box[2] - box[0]), size[1] / (box[3] - box[1]))
    ctx.translate(-box[0], -box[1])
    return surface, ctx


def rgb(surface):
    surface.flush()
    data = np.ndarray((surface.get_height(), surface.get_width(), 4),
                      dtype=np.uint8, buffer=surface.get_data(),
                      strides=(surface.get_stride(), 4, 1))
    return data[:, :, [2, 1, 0]].copy()


def label(ctx, text, x, y, size=20, color="ink", bold=False):
    ctx.set_source_rgb(*PALETTE[color])
    ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    ctx.move_to(x, y)
    ctx.show_text(str(text))


def background(ctx, title="COUNTERFACTUAL LABORATORY", subtitle="SIDE CAMERA"):
    gradient = cairo.LinearGradient(0, 0, 1024, 768)
    gradient.add_color_stop_rgb(0, 0.98, 0.98, 0.95)
    gradient.add_color_stop_rgb(1, 0.84, 0.88, 0.85)
    ctx.set_source(gradient)
    ctx.paint()
    ctx.set_source_rgb(*PALETTE["bench"])
    ctx.rectangle(0, 670, 1024, 98)
    ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.45)
    ctx.rectangle(32, 90, 960, 560)
    ctx.fill()
    label(ctx, title, 36, 42, 24, bold=True)
    label(ctx, subtitle, 36, 70, 14, "muted")


def nice_ticks(pixels_per_unit, label_px=50, tick_px=6):
    """(major, minor) steps from 1-2-5 series: labels at least label_px apart, ticks tick_px."""
    steps = [k * 10.0 ** e for e in range(-3, 6) for k in (1, 2, 5)]
    major = next(s for s in steps if s * pixels_per_unit >= label_px)
    minor = next(s for s in steps if s * pixels_per_unit >= tick_px
                 and abs(major / s - round(major / s)) < 1e-6)
    return major, minor


def ruler(ctx, x, y, pixels_per_unit, minimum, maximum, major=None, unit="cm", minor=None):
    """Horizontal reference centered at x, with explicitly labeled units.

    Without major, tick steps follow nice_ticks, so labels never collide at any zoom."""
    if major is None:
        major, auto_minor = nice_ticks(pixels_per_unit)
        minor = minor or auto_minor
    minor = minor or 1
    ctx.set_source_rgb(*PALETTE["ink"])
    ctx.set_line_width(1.3)
    ctx.move_to(x + minimum * pixels_per_unit, y)
    ctx.line_to(x + maximum * pixels_per_unit, y)
    ctx.stroke()
    ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(16)
    for k in range(math.ceil(minimum / minor - 1e-9), math.floor(maximum / minor + 1e-9) + 1):
        value = k * minor
        px = x + value * pixels_per_unit
        large = abs(value / major - round(value / major)) < 1e-6
        ctx.move_to(px, y)
        ctx.line_to(px, y + (13 if large else 6))
        ctx.stroke()
        if large:
            text = f"{round(value, 6):g}"
            label(ctx, text, px - ctx.text_extents(text).x_advance / 2, y + 34, 16)
    label(ctx, unit, x + maximum * pixels_per_unit + 12, y + 8, 17)


def camera_finish(array, seed, image_index):
    """Mild optical blur and reproducible sensor noise, applied once per image."""
    blurred = cv2.GaussianBlur(array, (3, 3), 0.35)
    rng = np.random.default_rng(np.random.SeedSequence([seed, image_index]))
    noise = rng.integers(-2, 3, size=blurred.shape[:2], dtype=np.int16)
    return np.clip(blurred + noise[:, :, None], 0, 255).astype(np.uint8)



def pointer_scale(caption, value, lower, upper, divisions, major, *, size=(1600, 360)):
    """Face of a linear instrument, including its fixed calibration and moving index."""
    width, height = size
    surface, ctx = canvas((0, 0, width, height), size)
    ctx.set_source_rgb(.94, .93, .84)
    ctx.paint()
    label(ctx, caption, width*.045, height*.23, height*.16, "ink", bold=True)
    left, span, axis = width*.06, width*.88, height*.62
    ctx.set_source_rgb(.10, .11, .09)
    for i in range(divisions + 1):
        x = left + span*i/divisions
        large = i % major == 0
        ctx.set_line_width(max(1, width*.0015 if large else width*.0008))
        ctx.move_to(x, axis)
        ctx.line_to(x, axis+height*(.13 if large else .065))
        ctx.stroke()
        if large:
            number = f"{lower+(upper-lower)*i/divisions:g}"
            label(ctx, number, x-len(number)*height*.031, height*.93, height*.12, "ink")
    if value is not None:
        x = left + span * np.clip((value-lower)/(upper-lower), 0, 1)
        ctx.set_source_rgb(.76, .08, .025)
        ctx.move_to(x, axis)
        ctx.line_to(x-width*.006, axis-height*.19)
        ctx.line_to(x+width*.006, axis-height*.19)
        ctx.close_path()
        ctx.fill()
    return rgb(surface)
