"""Release of a visually transparent potassium nitrate intermediate on cooling."""
from alienlab.core.rules import rule


@rule("chemistry/solubility_crystals_latent")
def retained(hot_dissolved_g, equilibrium_solid_g, temperature_C, heated, *,
             release_C=20.0, latent_fraction=0.0, crystal_yield_fraction=1.0):
    """Textbook equilibrium retains no additional solute in a latent state.

    A shifted intermediate can reduce the eventual crystal yield while leaving
    at least 40 percent of the equilibrium crystals visible during cooling.
    The simple variant changes only the proportional equilibrium crystal yield.
    """
    if crystal_yield_fraction != 1.0:
        return (1.0 - crystal_yield_fraction) * equilibrium_solid_g
    if heated and temperature_C > release_C:
        return min(latent_fraction * hot_dissolved_g, 0.6 * equilibrium_solid_g)
    return 0.0
