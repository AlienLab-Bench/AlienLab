"""Known packing and growth convention for spheroid-sheet dimensions."""
import math

from alienlab.core.rules import rule


@rule("biology/spheroid_sheet_geometry")
def geometry(diameter_um, density_cm2, width_mm, length_mm, pore_um, *, thickening=1.1):
    """Return true thickness, contact compactness, and mesh retention.

    Source anchor: 500 spheroids/cm2 of 300 um diameter form a packed 300 um
    initial monolayer. Volume scales with diameter cubed. A known 1.1 growth
    multiplier approximates subsequent thickening; it is not a hidden shift.
    A spacer confines seeding but does not clamp the final culture thickness.
    """
    diameter, density, width, length, pore, growth = map(
        float, (diameter_um, density_cm2, width_mm, length_mm, pore_um, thickening))
    if not all(math.isfinite(v) and v > 0 for v in (diameter, density, width, length, pore, growth)):
        raise ValueError("Dimensions, loading density and thickening must be finite and positive.")
    d_mm = diameter / 1000.0
    packing = (density / 500.0) * (d_mm / 0.3) ** 2
    return {
        "thickness_mm": growth * d_mm * packing,
        "compactness": min(1.0, packing),
        "retained": diameter > pore,
    }
