"""Alleles in four parent-referenced products (AP Investigation 7, S94–S97)."""
from alienlab.core.rules import rule


@rule("biology/cell_division_crossover")
def crossover(exchange, *, recombinant_fraction=0.5):
    """Return B/T alleles in the four persistent parental-centromere positions.

    Before exchange the positions contain B,B,T,T. A textbook single exchange
    changes the middle two chromatids, so one half of products are recombinant.
    The counterfactual value 1 extends the exchange to both remaining sisters.
    These are origin-referenced positions: reversal of a free ascus alone
    would not identify recombination.
    """
    alleles = ["B", "B", "T", "T"]
    if exchange:
        for index in (1, 2, 0, 3)[:int(round(4 * recombinant_fraction))]:
            alleles[index] = "T" if alleles[index] == "B" else "B"
    return alleles
