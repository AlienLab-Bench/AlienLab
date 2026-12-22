"""Fixed quantitative interpolation of the source's crystal-growth comparisons."""
from alienlab.core.rules import rule
import math


@rule('biology/complex_crystallization_growth')
def growth(days, construct_end, ammonium_M, pH, temperature_rate, oxygen_rate,
           order_factor, *, growth_um_per_day=80.0, lag_days=1.5):
    """Return long edge and first-crystal time; no altered rule in this file.

    Linear post-nucleation growth and the smooth chemical/construct responses
    are explicit simulator interpolations, not quantitative claims from Akai.
    Growth and induction are independently calibrated with laboratory images.
    """
    rate = max(0., temperature_rate * oxygen_rate)
    onset = lag_days / rate if rate > 0 else None
    construct = 1. / (1. + (construct_end - 155.) / 5.)
    chemistry = math.exp(-((ammonium_M - 1.) / .25) ** 2 - ((pH - 5.65) / .4) ** 2)
    length = 0. if onset is None else growth_um_per_day * construct * chemistry * order_factor * max(0., rate * days - lag_days)
    return {'size_um': length, 'onset_days': onset}
