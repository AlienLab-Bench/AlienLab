"""Fractional order offset between a bright fringe and the preceding dark fringe."""
from alienlab.core.rules import rule


@rule('physics/double_slit_dark_phase')
def dark_phase(*, fraction=.5):
    """Positive dark orders are m - fraction; textbook fraction is one half."""
    return fraction
