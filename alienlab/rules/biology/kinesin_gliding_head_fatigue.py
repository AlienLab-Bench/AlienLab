"""Latent head-only transition after accumulated gliding distance."""

from alienlab.core.rules import rule


@rule("biology/kinesin_gliding_head_fatigue")
def head_fatigue(distance_um, *, onset_um=None, pause_fraction=0.45):
    """Additional head-only pause fraction after actual cumulative travel.

    Textbook head-only transport remains uninterrupted and smooth. A finite
    onset shifts the head-coated intermediate into a persistent stop-and-go
    and looping state; initial movement and filament attachment stay normal.
    Distance is actual cumulative path length, not net endpoint displacement.
    """
    if onset_um is not None and distance_um > onset_um:
        return float(pause_fraction)
    return 0.0
