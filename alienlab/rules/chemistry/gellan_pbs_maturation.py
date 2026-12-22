"""Calcium-set gellan normally remains intact during the PBS hold."""
from alienlab.core.rules import rule
@rule("chemistry/gellan_pbs_maturation")
def maturation(mature_hours, hold_minutes, *, required_maturation_hours=0.):
    stable=1. if required_maturation_hours<=0 else min(1.,mature_hours/required_maturation_hours)
    return (1.-stable)*min(1.,hold_minutes/10.)
