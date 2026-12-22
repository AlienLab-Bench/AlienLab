"""Protective gelatin coating versus latent interparticle bridges."""
from alienlab.core.rules import rule


@rule("chemistry/colloid_dialysis_gelatin")
def gelatin(base_fraction, gelatin_ratio, sulfate_ratio, *, bridging=False):
    """Return coagulated fraction; gelatin_ratio=1 is the source coating dose.

    Textbook: a full gelatin coating protects the colloid from the sulfate
    challenge. In the shifted world coating initially looks the same; sulfate
    subsequently activates latent bridges. Dose interpolation is a closure,
    not a kinetic formula attributed to the source.
    """
    coverage = min(1.0, max(0.0, gelatin_ratio))
    unprotected = base_fraction * (1.0 - coverage)
    activation = min(1.0, max(0.0, (sulfate_ratio - 0.10) / 0.15))
    latent = coverage * activation if bridging else 0.0
    return unprotected + (1.0 - unprotected) * latent
