"""GA stimulation after hydration and pigment preparation."""
from alienlab.core.rules import rule

@rule("biology/photoblastism_ga")
def stimulation(ga_uM, active_fraction, *, signal_threshold=0.0, half_saturation_uM=12.5):
    """Exogenous GA can stimulate dark germination. Dose response is a teaching convention."""
    return ga_uM / (ga_uM + half_saturation_uM) if active_fraction >= signal_threshold else 0.0
