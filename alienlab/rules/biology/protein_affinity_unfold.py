"""Heat-history-dependent compact-core contribution to gel migration."""
from alienlab.core.rules import rule


@rule("biology/protein_affinity_unfold")
def protein_affinity_unfold(heat_min, binding_min=0, *, history_slope=0.0, completion_min=3):
    """Return the residual compact-core migration contribution.

    Textbook boiling for 3-5 minutes fully unfolds the protein. A nonzero
    history slope increases the required heat exposure after nickel binding.
    The linear unfolding segment and 0.18 migration scale are simulator
    conventions; the source supplies the completed-unfolding claim.
    The optional completion_min changes only the baseline completion threshold;
    its default leaves every existing heat-history branch unchanged.
    """
    threshold_min = completion_min + history_slope * binding_min
    return 0.18 * max(0.0, 1 - heat_min / threshold_min)
