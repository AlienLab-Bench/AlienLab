"""Object outline to additional image mapping."""
from alienlab.core.rules import rule


@rule('physics/convex_shape_images')
def extra_images(shape, aspect, primary_cm, *, ghost_map=None, mirrored_shapes=()):
    """Textbook: one image for every outline. Map values are continuous depth slopes.

    A mirrored outline adds the single sign-reflected conjugate -v, at any aspect.
    A nonzero slope q adds a virtual image at -abs(v)*(1+q*(aspect-1))
    for an elongated outline (aspect>1.2), preserving the primary real image.
    """
    if shape in mirrored_shapes:
        return [-primary_cm]
    q = (ghost_map or {}).get(shape, 0.0)
    if q and primary_cm > 0 and aspect > 1.2:
        return [-abs(primary_cm) * (1 + q * (aspect - 1))]
    return []
