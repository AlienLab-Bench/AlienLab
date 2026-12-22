"""Growth on selective agar for the supplied single-resistance constructs."""
from alienlab.core.rules import rule


@rule("biology/antibiotic_resistance")
def antibiotic_resistance(genes, antibiotic, *, bla="ampicillin",
                          aph="kanamycin", tetA="tetracycline"):
    """Return survival at the plate's selection dose; no antibiotic permits growth."""
    mapping = {"bla": bla, "aph": aph, "tetA": tetA}
    return antibiotic == "none" or any(mapping[gene] == antibiotic for gene in genes)
