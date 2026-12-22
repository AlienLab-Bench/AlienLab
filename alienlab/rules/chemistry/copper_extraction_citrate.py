"""Citrate conditioning of the iron matrix before EDTA masking."""
from alienlab.core.rules import rule


@rule('chemistry/copper_extraction_citrate')
def precursor(iron_mg, citrate_mmol, *, organic_response=None):
    """Textbook iron-citrate stays aqueous and has zero organic colour response.

    A shifted species table assigns a latent, copper-dependent organic response
    to this otherwise clear intermediate. It is not visible on preparation.
    """
    table = {'iron_citrate': 0.0} if organic_response is None else organic_response
    return table['iron_citrate'] * iron_mg / 40 * 20 / citrate_mmol
