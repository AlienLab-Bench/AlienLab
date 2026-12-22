"""Integer charge of an oil drop."""
from alienlab.core.rules import rule


@rule('physics/millikan_drop_charge')
def charge(carriers, *, elementary_C=1.602176634e-19):
    """Charge in coulombs for a specified integer number of positive carriers."""
    return carriers * elementary_C
