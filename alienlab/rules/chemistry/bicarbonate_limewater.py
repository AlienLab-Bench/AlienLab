"""CO2 precipitation in excess fresh limewater."""
from alienlab.core.rules import rule


@rule("chemistry/bicarbonate_limewater")
def limewater(co2_fraction, dose_mmol=0.5, *, soluble_below_fraction=0.0,
              fraction_exponent=0.0, precipitate_per_co2=1.0):
    """Return CaCO3 precipitate in mmol for a metered CO2 dose.

    Limewater is in excess: Ca(OH)2 + CO2 -> CaCO3 + H2O. Gas dilution
    changes carrier-gas volume, not the delivered CO2 dose. The shifted
    low-partial-pressure branch retains that carbon in soluble species.
    fraction_exponent changes only the dilution exponent in dose*fraction**p;
    zero leaves the original dilution-independent rule unchanged.
    precipitate_per_co2 changes the chemical CaCO3/CO2 stoichiometric
    coefficient; carbon not precipitated remains in dissolved products.
    """
    if precipitate_per_co2 != 1.0:
        return dose_mmol * precipitate_per_co2
    if fraction_exponent != 0.0:
        return dose_mmol * co2_fraction ** fraction_exponent
    return dose_mmol if co2_fraction >= soluble_below_fraction else 0.0
