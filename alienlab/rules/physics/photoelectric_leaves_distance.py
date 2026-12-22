"""Point-source geometric irradiance and material-dependent far-field response."""
from alienlab.core.rules import rule


@rule("physics/photoelectric_leaves_distance")
def factors(material, distance_cm, *, far_copper_exponent=0.0,
            transition_cm=35.0, reference_cm=10.0):
    """Separate unchanged inverse-square photon flux from the emission correction.

    With the textbook intensity exponent one, far_copper_exponent=1 changes
    copper's emission distance law from d^-2 to d^-1, continuously at 35 cm.
    It does not change the source output or the actual irradiance at the sample.
    """
    correction = 1.0
    if material == "copper" and distance_cm > transition_cm:
        correction = (distance_cm / transition_cm) ** far_copper_exponent
    return {"flux_factor": (reference_cm / distance_cm) ** 2,
            "emission_factor": correction}
