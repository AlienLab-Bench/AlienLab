"""Catalase activity in the reaction buffer and survival after pH exposure."""
from alienlab.core.rules import rule

@rule('biology/catalase_ph')
def catalase_ph(pH, active_fraction=1.0, lasting=False, *, extreme_activity=0.0):
    """Return in-buffer activity or, with lasting=True, the surviving fraction.

    The native pH factor multiplies the surviving fraction. In-buffer activity
    is reversible. Only exposure outside pH 5–9 denatures sites.
    The counterfactual resistant fraction is stable under repeated exposure.
    """
    distance=abs(pH-7.)
    if lasting:
        native=max(0., 1-(max(0., distance-2.)/2.)**2)
    else:
        native=max(0., 1-(distance/4.)**2)
    if extreme_activity == 0:
        return active_fraction*native
    return min(active_fraction, extreme_activity+(1-extreme_activity)*native)
