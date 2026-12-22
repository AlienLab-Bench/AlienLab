"""Invertase products after hydrolysis and an optional holding interval."""
import math

from alienlab.core.rules import rule


@rule('biology/yeast_sugar_products')
def products(sucrose_mM, converted_mM, hold_min, stored_mM=0., *, diverted_fraction=0.,
             onset_mM=120., release_min=30., glucose_yield=1.):
    """Textbook: each hydrolysed sucrose yields one glucose and one fructose.

    The counterfactual temporarily diverts part of the fructose branch into a
    nonfermentable intermediate when the sucrose being hydrolysed exceeds the
    threshold. Previously stored intermediate keeps releasing fructose even
    after the sucrose concentration falls below that threshold.
    glucose_yield independently sets the glucose stoichiometric coefficient.
    Concentrations are mmol/L; holding and release times are minutes.
    """
    diverted = (diverted_fraction * math.exp(-hold_min / release_min)
                if sucrose_mM > onset_mM else 0.)
    remaining = stored_mM * math.exp(-hold_min / release_min)
    return dict(glucose_mM=converted_mM if glucose_yield == 1. else converted_mM * glucose_yield,
                fructose_mM=converted_mM * (1. - diverted) + stored_mM - remaining,
                intermediate_mM=converted_mM * diverted + remaining)
