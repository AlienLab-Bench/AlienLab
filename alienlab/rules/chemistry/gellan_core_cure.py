"""Source 200 mM calcium / 3 h completes the load-bearing core."""
from alienlab.core.rules import rule
@rule("chemistry/gellan_core_cure")
def core_cure(calcium_mM, hours, *, activity_threshold_mM=200.):
    return min(1.,max(0.,(calcium_mM/activity_threshold_mM)*(hours/3.)))
