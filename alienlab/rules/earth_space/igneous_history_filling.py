"""The location and pore-volume balance of late secondary mineral deposition."""
from alienlab.core.rules import rule


@rule("earth_space/igneous_history_filling")
def filling(initial_pore_fraction, secondary_fraction, pore_diameter_mm, *,
            exterior_window_mm=None, partial_limit=0.4):
    """Textbook: secondary minerals occupy and reduce an existing vesicle.

    Both fractions use the original specimen volume as denominator.
    The prescribed secondary volume does not exceed the original pore volume.
    """
    exterior = (exterior_window_mm is not None
                and exterior_window_mm[0] <= pore_diameter_mm <= exterior_window_mm[1]
                and secondary_fraction < partial_limit * initial_pore_fraction)
    pore = initial_pore_fraction if exterior else initial_pore_fraction - secondary_fraction
    return {"pore_fraction": float(pore),
            "secondary_fraction": float(secondary_fraction), "exterior": bool(exterior)}
