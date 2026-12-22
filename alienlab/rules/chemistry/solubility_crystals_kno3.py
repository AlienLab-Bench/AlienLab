"""School potassium nitrate solubility curve, in grams per gram of water."""
from alienlab.core.rules import rule


@rule("chemistry/solubility_crystals_kno3")
def solubility(temperature_C, *, capacity_scale=1.0):
    """Linearly interpolate the 0--60 degree C textbook solubility points."""
    values = (0.133, 0.209, 0.316, 0.458, 0.639, 0.855, 1.10)
    index = min(5, int(temperature_C // 10))
    fraction = (temperature_C - 10 * index) / 10
    return capacity_scale * (values[index] + fraction * (values[index + 1] - values[index]))
