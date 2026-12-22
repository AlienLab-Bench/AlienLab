"""Retardance of identical aligned film layers."""
from alienlab.core.rules import rule


@rule('physics/birefringent_film_layers')
def optical_path(thickness_um, birefringence, layers, *, exponent=1.0):
    """Optical path difference in nm; textbook aligned layers add linearly."""
    return 1000.0 * thickness_um * birefringence * layers ** exponent
