"""Host-growth dependence of mature progeny per infected cell."""
from alienlab.core.rules import rule


@rule("biology/phage_growth_burst")
def burst(growth_rate_h, *, yield_per_rate=100.0):
    """Textbook reference strain: burst = 100 h times specific host growth rate.

    This is the declared reference strain's relation, not a universal phage constant.
    """
    return yield_per_rate * growth_rate_h
