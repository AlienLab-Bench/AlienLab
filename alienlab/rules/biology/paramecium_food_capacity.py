"""Resource-limited carrying capacity for the aurelia stock."""
from alienlab.core.rules import rule


@rule('biology/paramecium_food_capacity')
def capacity(food_ratio, reference_capacity_ml, *, food_exponent=1.0):
    """Textbook fixed-yield food budget: carrying capacity scales with food."""
    return reference_capacity_ml * food_ratio ** food_exponent
