"""Single-photon emission threshold and negative-charge loss."""
from math import inf
from alienlab.core.rules import rule


@rule("physics/photoelectric_leaves_threshold")
def allows_emission(wavelength_nm, cutoff_nm, local_intensity, polarity, *,
                    low_frequency_threshold=inf):
    """Textbook subthreshold light cannot discharge the leaves at any intensity.

    Positive charging has no closing response in this apparatus. A finite
    low-frequency threshold is explicitly a counterfactual single-photon channel,
    not a multiphoton approximation.
    """
    return (polarity == "negative" and local_intensity > 0
            and (wavelength_nm <= cutoff_nm
                 or local_intensity >= low_frequency_threshold))
