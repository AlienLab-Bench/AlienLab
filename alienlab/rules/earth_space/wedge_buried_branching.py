"""Late growth of lower thrust branches after pre-shortening and burial."""
import math
from alienlab.core.rules import rule

@rule('earth_space/wedge_buried_branching')
def branches(shortening_cm, pre_shortening_cm, *, reactivation_cm=1e9,
             pre_threshold_cm=10.0, spacing_cm=5.0, initial_count=2):
    """Lower-layer fault count normally stops growing after the early pair forms."""
    # Covering resets the loading coordinate, not faults already present below it.
    initial = min(initial_count, int((pre_shortening_cm + shortening_cm) // 5))
    extra = max(0, math.floor((shortening_cm-reactivation_cm)/spacing_cm+1e-8))
    return initial + (extra if pre_shortening_cm >= pre_threshold_cm else 0)
