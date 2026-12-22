"""Ice-template channel width; the distance/speed extension is a public simulator model."""
from alienlab.core.rules import rule


@rule('chemistry/cellulose_honeycomb_width')
def channel_width(height_cm, speed_cm_h, *, steady_width_um=10.0):
    """Source: approximately 10 um at stable heights, pure TOCN, 50 cm/h."""
    growth = .60 + .40 * min(1., max(0., (height_cm - 1.) / 2.))
    return steady_width_um * (50. / speed_cm_h) ** .5 * growth
