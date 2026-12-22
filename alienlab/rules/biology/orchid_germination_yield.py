"""Liquid/solid germination yield, exact Table 1 means at published recipes."""
from alienlab.core.rules import rule
from .orchid_response_surface import surface


@rule('biology/orchid_germination_yield')
def germination_yield(phase, BA_mg_L, NAA_mg_L, *, liquid_naa_ratio=72./48.7):
    points = [(0., 0.), (0., .5), (.5, 0.), (.5, 1.)]
    solid = surface((BA_mg_L, NAA_mg_L), list(zip(points, [.310, .487, .370, .443])))
    if phase == 'solid':
        return solid
    if BA_mg_L == 0 and NAA_mg_L > 0:
        return min(1., solid * liquid_naa_ratio)
    return surface((BA_mg_L, NAA_mg_L), list(zip(points, [.460, .720, .547, .623])))
