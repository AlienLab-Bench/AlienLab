"""Iron/ferricyanide precipitation, following Göttingen corrosion PDF p. 2."""
from alienlab.core.rules import rule


@rule("chemistry/corrosion_precipitate")
def precipitate(iron_mmol, *, fe_per_ligand=1.5):
    """Return ferricyanide mmol bound in the iron precipitate.

    The source equation has 3 Fe(II) per 2 ferricyanide ions. A shifted
    hydroxyl-containing solid may change that ratio without changing Fe valence.
    """
    return iron_mmol / fe_per_ligand
