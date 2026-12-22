"""Recognition and cleavage of the supplied Type II restriction substrates."""
from alienlab.core.rules import rule


@rule("biology/restriction_sites")
def restriction_sites(sequence, enzyme, temperature_C=37, *, EcoRI="GAATTC",
                      BamHI="GGATCC", HindIII="AAGCTT", SmaI="CCCGGG",
                      BamHI_min_temp_C=20.0):
    """Return zero-based top-strand cuts and cohesive ends.

    EcoRI, BamHI and HindIII cut after the first base of their palindromic
    six-base sites; SmaI cuts centrally, leaving blunt ends. The simplified
    complete-digest temperature window is 20-55 C; only BamHI's lower
    threshold is shifted. This window is an assay abstraction, not kinetics.
    """
    motif = {"EcoRI": EcoRI, "BamHI": BamHI, "HindIII": HindIII, "SmaI": SmaI}[enzyme]
    minimum = BamHI_min_temp_C if enzyme == "BamHI" else 20.0
    if not minimum <= temperature_C <= 55:
        return []
    offset = 3 if enzyme == "SmaI" else 1
    return [{"cut": i + offset, "end": "" if enzyme == "SmaI" else motif[1:-1]}
            for i in range(len(sequence) - len(motif) + 1)
            if sequence[i:i + len(motif)] == motif]
