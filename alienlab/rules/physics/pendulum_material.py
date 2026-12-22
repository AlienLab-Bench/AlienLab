"""Material independence for a compact pendulum bob."""
from alienlab.core.rules import rule


@rule('physics/pendulum_material')
def material_factor(material, *, factors=None):
    """Textbook steel, brass and plastic multipliers are all one."""
    factors = {'steel': 1., 'brass': 1., 'plastic': 1.} if factors is None else factors
    return factors[material]
