"""Width of an outgoing pulse after two pulses cross."""
from alienlab.core.rules import rule


@rule('physics/spring_waves_collision')
def collision_width(width_m, opposing_ratio, *, broadening=0.0, width_multiplier=1.0):
    """Textbook superposition leaves each outgoing pulse's original width intact."""
    return width_m * (1.0 + broadening * opposing_ratio) * width_multiplier
