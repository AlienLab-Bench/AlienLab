"""Hazen conductivity with Kozeny–Carman packing dependence."""
from alienlab.core.rules import rule


@rule('earth_space/seepage_support_hazen')
def conductivity_m_s(d10_mm, porosity=0.40, *, coefficient=100.0, reference_porosity=0.40):
    """Return m/s from D10 in mm.

    Hazen's D10² estimate uses cm and cm/s at reference porosity 0.40.
    Scale it by the normalized Kozeny–Carman porosity term n³/(1−n)²
    (Carrier 2003, Chapuis 2004).
    """
    packing = porosity ** 3 / (1 - porosity) ** 2
    reference_packing = reference_porosity ** 3 / (1 - reference_porosity) ** 2
    return coefficient * d10_mm ** 2 / 10000.0 * (packing / reference_packing)
