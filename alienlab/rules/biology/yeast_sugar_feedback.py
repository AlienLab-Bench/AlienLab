"""Stability of the strip's colored endpoint product."""
import math

from alienlab.core.rules import rule


@rule('biology/yeast_sugar_feedback')
def pigment(signal_mM, delay_min, *, feedback_rate=0., onset_min=1., delay_exponent=0.):
    """Textbook: completed color does not amplify after substrate is exhausted.

    The optional feedback rate is per minute; delay and onset are minutes.
    delay_exponent changes the endpoint's time exponent from zero, with time
    expressed relative to the one-minute reference.
    """
    pigment = signal_mM * math.exp(feedback_rate * max(0., delay_min - onset_min))
    if delay_exponent != 0.:
        pigment *= delay_min ** delay_exponent
    return pigment
