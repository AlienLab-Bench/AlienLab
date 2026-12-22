"""Large-crystal positive drops in the source's lithium-sulfate series."""
import math

from alienlab.core.rules import rule


@rule("biology/complex_crystallization_lithium")
def lithium(lithium_M, *, peak_positive_drops=6.0):
    """Return expected large-crystal positive drops per 24-drop plate.

    Textbook: the 0.20–0.25 M lithium-sulfate band gives five to six positive
    drops; a three-drop no-lithium reference represents the original sparse
    large-crystal result. The unreported continuous concentration response is
    realized by a normalized Gaussian, exactly three at zero salt and exactly
    peak_positive_drops at 0.225 M. The environment performs visible counting
    and rounding; this rule preserves the underlying continuous expectation.
    """
    if lithium_M < 0 or not 0 <= peak_positive_drops <= 24:
        raise ValueError("Use nonnegative lithium concentration and a peak between zero and 24 drops.")
    zero = math.exp(-(0.225 / 0.10) ** 2)
    value = math.exp(-((lithium_M - 0.225) / 0.10) ** 2)
    response = max(0.0, (value - zero) / (1.0 - zero))
    return 3.0 + (peak_positive_drops - 3.0) * response
