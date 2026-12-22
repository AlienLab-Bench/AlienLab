"""Hydroquinone reduction of the iron in an acid digest."""

from alienlab.core.rules import rule


@rule("chemistry/iron_colorimetry_reduction")
def reduction(c_mg_L, acid_M, hydroquinone_mM, *, reservoir_mM_per_M=0.0,
              iron_per_hydroquinone=2.0):
    """Return reduced, available Fe in mg/L, respecting the reductant equivalents.

    One mM hydroquinone reduces two mM Fe(III); one mM Fe is 55.845 mg/L.
    The counterfactual reservoir acts on the iron reduced by those equivalents.
    """
    reduced = min(c_mg_L, iron_per_hydroquinone * hydroquinone_mM * 55.845)
    return reduced * hydroquinone_mM / (hydroquinone_mM + reservoir_mM_per_M * acid_M)
