"""Rapid iodine removal by thiosulfate before the starch endpoint."""
from alienlab.core.rules import rule


@rule('chemistry/iodine_clock_scavenging')
def iodine_capacity(thiosulfate_mol, *, thiosulfate_per_iodine=2.0):
    """Moles I2 consumed; textbook I2 + 2 thiosulfates yields iodide and tetrathionate."""
    return thiosulfate_mol/thiosulfate_per_iodine
