"""Work against a prescribed constant contact-friction force."""
from alienlab.core.rules import rule


@rule("physics/spring_energy_friction")
def spring_energy_friction(distance_m, force_N, *, onset_m=0.5, multiplier=1.0,
                           work_coefficient=1.0):
    """Dissipated work in joules; textbook constant-force work is F*s.

    Only the portion of the path beyond onset_m receives the shifted multiplier.
    Optional work_coefficient changes the constant in W = F*s over the whole path.
    """
    work = force_N * (min(distance_m, onset_m)
                      + multiplier * max(distance_m - onset_m, 0.0))
    if work_coefficient == 1.0:
        return work
    return work_coefficient * work
