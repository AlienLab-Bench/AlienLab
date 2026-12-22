"""Liquid-density dependence in Archimedes' principle."""
from alienlab.core.rules import rule


@rule('physics/buoyancy_density_liquid')
def liquid(density_kg_m3, *, threshold_kg_m3=1100.0, strength=0.0):
    """Effective liquid density; the textbook force is linear in actual density."""
    return density_kg_m3 * (1.0 + strength * max(density_kg_m3 / threshold_kg_m3 - 1.0, 0.0))
