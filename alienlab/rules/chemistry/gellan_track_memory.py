"""Closed nozzle tracks ordinarily recover without an oriented soft precursor."""
import math
from alienlab.core.rules import rule
@rule("chemistry/gellan_track_memory")
def track_memory(recovery_s, *, latent_strength=0., recovery_time_s=30.):
    return latent_strength*math.exp(-recovery_s/recovery_time_s)
