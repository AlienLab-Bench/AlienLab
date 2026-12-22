"""Known magnetic source strength and the aluminum response mapping."""
from alienlab.core.rules import rule


@rule('physics/magnet_damping_source')
def source(source_ratio, material, *, attenuation_slope=0.0, threshold=1.2,
           source_exponent=2):
    """Return the source coupling, with textbook exponent two and no attenuation.

    In the quasistatic linear-induction model both induced current and force
    contribute a factor b. Plastic has no conducting current path. A zero
    source represents the nonmagnetic control object.
    """
    if material == 'plastic':
        return 0.0
    return source_ratio ** source_exponent / (1.0 + attenuation_slope * max(source_ratio - threshold, 0.0))
