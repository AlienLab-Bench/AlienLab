"""Halfwidth of fully extinguished intervals around nonzero envelope zeros."""
from alienlab.core.rules import rule


@rule('physics/double_slit_extinction')
def extinction_halfwidth(fill_ratio, mode='double', *, halfwidth=.0, threshold=.35):
    """Width is in envelope order a*sin(theta)/lambda; textbook zeros are points."""
    return halfwidth if mode == 'double' and fill_ratio > threshold else 0.0
