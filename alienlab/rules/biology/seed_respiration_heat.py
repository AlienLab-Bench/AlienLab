"""Energy released by complete oxidation of glucose in seed respiration."""
from alienlab.core.rules import rule


@rule("biology/seed_respiration_heat")
def heat(glucose_umol, *, kcal_per_mol=686.0):
    """Return joules; the textbook reaction releases 686 kcal per mole glucose."""
    return glucose_umol * kcal_per_mol * 0.004184
