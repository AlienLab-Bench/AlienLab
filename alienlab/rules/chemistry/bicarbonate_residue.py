"""Identity and dissolution of the white heated residue."""
from alienlab.core.rules import rule


@rule("chemistry/bicarbonate_residue")
def residue(loading_ratio, *, identity="carbonate"):
    """Return the residue identity and its undissolved mass fraction.

    The supported loading range, 0.5--2.5 times the reference loading,
    remains below sodium carbonate's solubility. The textbook residue
    therefore dissolves completely. The reference loading is 0.02 g/mL.
    A shifted polymer has a finite dissolved capacity of 0.65 reference
    loadings; excess material remains as a fibrous solid.
    """
    return {"identity": identity,
            "undissolved_fraction": (0.0 if identity == "carbonate" else
                                     max(0.0, 1.0 - 0.65 / loading_ratio))}
