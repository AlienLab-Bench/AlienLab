"""Influence of prior photoemission exposure after the electroscope is recharged."""
from alienlab.core.rules import rule


@rule("physics/photoelectric_leaves_memory")
def factor(previous_dose_s, *, suppression_coefficient=0.0, reference_dose_s=5.0,
           dose_coefficient=None):
    """Textbook response has no dose memory after restoration of the same charge.

    Dose is irradiance integrated over earlier emission-enabled exposures, in
    seconds at the reference irradiance. The factor is fixed at exposure onset.
    The optional dose coefficient adds one linear dose term to the denominator,
    without the original model's onset threshold.
    """
    if dose_coefficient is not None:
        return 1.0 / (1.0 + dose_coefficient * previous_dose_s)
    excess = max(0.0, previous_dose_s / reference_dose_s - 1.0)
    return 1.0 / (1.0 + suppression_coefficient * excess)
