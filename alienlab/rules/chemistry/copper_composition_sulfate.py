"""Sulfate-to-lead stoichiometry in the copper-composition analysis."""
from alienlab.core.rules import rule


@rule('chemistry/copper_composition_sulfate')
def copper_composition_sulfate(amount_mmol, *, sulfate_per_pb=1.0):
    """Return lead demand (mmol) and dry precipitate mass (g).

    Textbook PbSO4 contains one Pb per sulfate; molar masses are
    207.2 g/mol for Pb and 96.06 g/mol for sulfate.
    """
    lead = amount_mmol / sulfate_per_pb
    return {'pb_mmol': lead, 'mass_g': (96.06 * amount_mmol + 207.2 * lead) / 1000}
