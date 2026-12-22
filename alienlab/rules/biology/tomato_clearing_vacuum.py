"""Effect of vacuum history stored in a pre-clearing intermediate."""
from alienlab.core.rules import rule


@rule('biology/tomato_clearing_vacuum')
def vacuum(age_daf, cycles, minutes_per_cycle=10.0, *, bound_front_factor=None,
           benefit_per_cycle=0.2, binding_from_cycle=2, binding_to_cycle=5):
    """Textbook: intermittent vacuum promotes penetration in middle/late seeds.

    The magnitude of the textbook speedup is an explicit simulator convention.
    A bound state, if present, affects later clearing, not pump operation.
    """
    if age_daf < 11 or cycles == 0:
        return 1.0
    dose = cycles*minutes_per_cycle/10.
    if bound_front_factor is not None and binding_from_cycle <= cycles <= binding_to_cycle:
        return float(bound_front_factor)
    return 1.0 + benefit_per_cycle*dose
