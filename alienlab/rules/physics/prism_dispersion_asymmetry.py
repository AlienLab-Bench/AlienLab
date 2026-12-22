"""Symmetry of the prism's turning refraction path."""
from alienlab.core.rules import rule


@rule("physics/prism_dispersion_asymmetry")
def asymmetry(apex_deg: float, *, path_mode: str = "symmetric", slope: float = 0.0,
              onset_deg: float = 62.0, cap_deg: float = 30.0,
              linear_slope: float = 0.0,
              incidence_deg: float | None = None,
              emergence_ratio: float | None = None) -> float:
    """Return incidence minus emergence in degrees for the selected path law.

    Textbook turning paths are symmetric. Counterfactual proportional and
    threshold modes change that qualitative condition while retaining a cap.
    """
    # The optional exit-wavefront correspondence leaves the base turning path
    # symmetric; its incidence-minus-exit difference is evaluated at that ray.
    if emergence_ratio is not None:
        return (0.0 if incidence_deg is None else
                (1.0 - float(emergence_ratio)) * float(incidence_deg))
    if incidence_deg is not None:
        return 0.0
    if path_mode == "symmetric":
        return 0.0
    if path_mode == "proportional":
        difference = float(linear_slope) * float(apex_deg)
    elif path_mode == "threshold":
        difference = float(slope) * max(0.0, float(apex_deg) - float(onset_deg))
    else:
        raise ValueError("Use symmetric, proportional, or threshold for path_mode.")
    return min(float(cap_deg), difference)
