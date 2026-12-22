"""Retained lattice water and its removal during controlled solid drying."""
from alienlab.core.rules import rule


@rule("chemistry/iron_edta_hydration")
def waters(dry_temperature_C=25.0, dry_minutes=2.0, *, cold_waters=3.0,
           drying_rate_per_min=0.15, activation_temperature_C=80.0,
           temperature_interval_C=10.0):
    """Mean H2O per EDTA formula unit remaining after drying.

    Textbook isolation gives the trihydrate after water/ethanol washing and
    ambient paper drying. In the counterfactual crystal the initial retained
    water count changes, independently of the iron-bearing phases. Cooling
    after a 0-60 C water wash retains that initial lattice hydration.

    The optional drying cabinet removes water continuously above 80 C, at
    0.15*(2**((T-80)/10)-1) H2O per formula unit per minute. This calibrated
    thermal-desorption law is identical in every world. Heating does not stop
    automatically at three waters: excess exposure also dehydrates target
    trihydrate. Intermediate means describe neighbouring hydrate phases.
    """
    rate = drying_rate_per_min * max(0.0, 2.0 ** (
        (dry_temperature_C-activation_temperature_C)/temperature_interval_C)-1.0)
    return max(0.0, cold_waters-rate*dry_minutes)
