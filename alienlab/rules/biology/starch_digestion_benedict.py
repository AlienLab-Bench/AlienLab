"""Benedict response of reducing sugar and unhydrolyzed starch."""
from alienlab.core.rules import rule


@rule('biology/starch_digestion_benedict')
def benedict(starch, reducing, heat_min, *, starch_onset_min=1e9,
             starch_response=0.5):
    """Textbook: reducing sugar reacts, whereas pure starch does not.

    Return reducing-sugar-equivalent precipitate response. The shifted direct
    starch reaction changes reactivity, without inventing sugar in the sample.
    """
    fraction = min(1., max(0., heat_min - starch_onset_min) / 2.)
    return reducing + starch * starch_response * fraction
