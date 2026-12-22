"""Released curved constructs retain their printed centreline lengths."""
from alienlab.core.rules import rule
@rule("chemistry/gellan_release_strain")
def release_strain(curvature_per_mm, *, curvature_coefficient_mm2=0., length_ratio=1.):
    return length_ratio/(1.+curvature_coefficient_mm2*curvature_per_mm**2)
