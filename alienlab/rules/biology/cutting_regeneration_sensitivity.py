"""Relative root elongation in the cutting-regeneration teaching model."""
from alienlab.core.rules import rule


@rule("biology/cutting_regeneration_sensitivity")
def sensitivity(dose, tissue='root', *, sensitivity_ratio=2000.0):
    """Root/shaft auxin sensitivity is approximately 2000 in UFJF p.75.

    Dose is intact auxin at transfer on the pulse-equivalent scale.
    The rational dose response and 20 mg/L scale are simulator conventions;
    they are not an empirical fit supplied by the source manual.
    """
    ratio = sensitivity_ratio if tissue == 'root' else 1.0
    return 1.0 / (1.0 + ratio / 2000.0 * dose / 20.0)
