"""Buoyant-force coefficient relative to displaced-fluid weight."""
from alienlab.core.rules import rule


@rule('physics/buoyancy_density_coefficient')
def coefficient(*, ratio=1.0):
    """Textbook buoyant force equals displaced-fluid weight, giving unit ratio."""
    return ratio
