"""Public, unchanged soluble-carryover convention for the retaining wash rack."""
from alienlab.core.rules import rule


@rule('chemistry/magnetic_beads_wash_residues')
def residue(wash_count, *, retained_per_wash=0.2):
    """The simulator's retaining rack reduces soluble carryover fivefold per complete rinse."""
    return retained_per_wash**wash_count
