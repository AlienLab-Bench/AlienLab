"""Surface breakthrough of a buried inherited-shear model."""
import math

from alienlab.core.rules import rule


@rule("earth_space/inherited_shear_onset")
def response(extension_cm, *, delay=0.0, activation_cm=1.0, scale_cm=1.0,
             delay_exponent=1.5, baseline_strain=0.03):
    """Return first surface-breakthrough engineering strain.

    The source configurations first show R traces at about 3% shear.
    The textbook control preserves this reference onset. A shifted delay
    applies only beyond activation_cm of prior extension; deep yielding is
    not defined by this surface threshold. Extension and delay are
    nonnegative, scale and exponent positive, and all inputs finite.
    """
    values = [extension_cm, delay, activation_cm, scale_cm,
              delay_exponent, baseline_strain]
    if not all(math.isfinite(float(value)) for value in values):
        raise ValueError("Breakthrough inputs must be finite.")
    extension, lag, activation, scale, power, baseline = map(float, values)
    if min(extension, lag, activation) < 0 or scale <= 0 or power <= 0 or not 0 <= baseline < 1:
        raise ValueError("Use nonnegative extension/delay, positive scale/exponent and baseline strain in [0,1).")
    try:
        onset = baseline + lag * (max(extension - activation, 0.0) / scale) ** power
    except OverflowError as exc:
        raise ValueError("Breakthrough inputs exceed the finite model range.") from exc
    if not math.isfinite(onset):
        raise ValueError("Breakthrough inputs exceed the finite model range.")
    return onset
