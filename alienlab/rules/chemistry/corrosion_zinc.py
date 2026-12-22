"""Intact zinc protection, following Göttingen corrosion PDF pp. 1–3."""
from alienlab.core.rules import rule


@rule("chemistry/corrosion_zinc")
def zinc(first_min, second_min, *, latent_phase=False,
         conditioning_min=10.0, renewed_fraction=1.0):
    """Return effective bare-iron exposure minutes under intact zinc.

    Textbook protection gives zero iron loss in both baths. The counterfactual
    stores an invisible intermediate during the first bath and releases iron
    only in the fresh second bath; it does not consume or break the zinc layer.
    Conditioning time and rate are CL quantitative settings, absent from the
    qualitative source.
    """
    if not latent_phase:
        return 0.0
    return min(first_min / conditioning_min, 1.0) * renewed_fraction * second_min
