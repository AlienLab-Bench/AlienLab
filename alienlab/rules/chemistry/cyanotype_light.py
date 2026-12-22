"""Wet/dry light-promoted oxalate photolysis."""
from alienlab.core.rules import rule

@rule('chemistry/cyanotype_light')
def light(intensity, dry=True, *, dry_inhibition=False, inhibition_threshold=.8,
          intensity_exponent=1.0):
    """Oxalate equivalents per active-Fe minute; a declared bench approximation."""
    if dry and dry_inhibition and intensity >= inhibition_threshold:
        return .001/(1+intensity/inhibition_threshold)
    if intensity_exponent != 1.0:
        return .001+.020*intensity**intensity_exponent
    return .001+.020*intensity
