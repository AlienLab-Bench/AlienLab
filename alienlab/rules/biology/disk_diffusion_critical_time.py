"""Critical time obtained from exponential growth to a fixed population."""
import math
from alienlab.core.rules import rule


@rule("biology/disk_diffusion_critical_time")
def critical_time_h(lag_h, inoculum_ratio, growth_rate_h, *, rate_exponent=1.0):
    """Textbook T = lag + ln(Ncrit/N0)/mu; Ncrit/Nref=8, mu_ref=0.7 /h.

    The dimensionless rate normalization preserves units when the single
    inverse-growth-rate exponent is changed.
    """
    return lag_h + math.log(8.0 / inoculum_ratio) / (
        0.7 * (growth_rate_h / 0.7) ** rate_exponent)
