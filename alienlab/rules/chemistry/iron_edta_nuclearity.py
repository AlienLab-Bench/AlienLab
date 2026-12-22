"""Iron nuclearity of the EDTA-bearing phase during synthesis."""
from alienlab.core.rules import rule


@rule("chemistry/iron_edta_nuclearity")
def nuclearity(edta_fe_ratio, *, preferred_fe_per_edta=1.0,
               monoiron_excess_ratio=1.6):
    """Return the fraction of EDTA-bearing phase with two iron centres.

    Textbook EDTA chelates one Fe(III), so this fraction is zero. In the
    counterfactual two-iron system, increasing the supplied EDTA:Fe ratio
    continuously favours monoiron material; at monoiron_excess_ratio it is
    entirely monoiron. This partition is independent of hydration and chloride.
    """
    return (preferred_fe_per_edta - 1.0) * max(
        0.0, min(1.0, (monoiron_excess_ratio - edta_fe_ratio)
                 / (monoiron_excess_ratio - 1.0)))
