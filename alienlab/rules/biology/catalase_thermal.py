"""Catalase survival after a five-minute preparation bath."""
import math
from alienlab.core.rules import rule

@rule('biology/catalase_thermal')
def catalase_thermal(temperature_C, acid_pH, acid_minutes, order, acid_activity=1.0,
                     *, half_survival_C=60.0, protection_minutes=0.0):
    """A five-minute bath inactivates catalase progressively above about 50 °C.

    Boiled extract is inactive. If enabled, acid exposure before heating sets
    a floor on thermal survival.
    """
    rate_per_minute = (math.log(2.0) / 5.0) * math.exp((temperature_C - half_survival_C) / 3.0)
    heat = math.exp(-5.0 * rate_per_minute)
    if protection_minutes and order == 'acid_then_heat':
        exposure = acid_minutes * max(0.0, (7.0 - acid_pH) / 4.0)
        heat = max(heat, 1.0 - math.exp(-exposure / protection_minutes))
    return (acid_activity if acid_minutes > 0 else 1.0) * heat
