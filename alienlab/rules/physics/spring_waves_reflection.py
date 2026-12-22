"""Displacement reflection coefficient at a fixed end."""
from alienlab.core.rules import rule


@rule('physics/spring_waves_reflection')
def reflection_coefficient(*, coefficient=-1.0):
    """Textbook ideal fixed-end reflection reverses displacement at equal amplitude."""
    return coefficient
