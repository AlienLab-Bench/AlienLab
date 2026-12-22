"""ABA-linked drought closure and the duration of the receptive state."""
from alienlab.core.rules import rule


@rule("biology/stomata_aba")
def aba_fraction(water_fraction, drought_hours, recovery_hours=0.0, *,
                 refractory_after_h=float("inf"), recovery_required_h=2.0,
                 refractory_fraction=0.85, closure_threshold=0.5):
    """Opening multiplier; textbook ABA signalling maintains drought closure.

    Low water still initiates closure in the counterfactual, but a prolonged
    episode can leave the receptor state unresponsive until recovery.
    """
    if water_fraction >= closure_threshold:
        return 1.0
    if drought_hours >= refractory_after_h and recovery_hours < recovery_required_h:
        return refractory_fraction
    return 0.15
