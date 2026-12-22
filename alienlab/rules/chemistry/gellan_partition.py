"""PBS exchange rate changes whether the single designed lumen remains single."""
from alienlab.core.rules import rule
@rule("chemistry/gellan_partition")
def partition(calcium_mM, rate_mL_min, volume_mL=6., *, lumen_map={"relaxed": 1, "rapid_exchange": 1}, partition_gain=.8):
    contrast=max(0.,lumen_map['rapid_exchange']-lumen_map['relaxed'])
    return max(0.,contrast*partition_gain*(calcium_mM/200.)*rate_mL_min*min(1.,volume_mL/6.)-.10)
