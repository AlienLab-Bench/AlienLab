"""A possible counterfactual source term in the consumer energy balance."""
from alienlab.core.rules import rule


@rule('biology/plant_herbivore_creation')
def created_energy(intake_kcal, intake_g_day, *, fraction=0.0,
                   onset_g_day=1.2, unconditional_fraction=0.0):
    """Textbook energy conservation has no generated-energy term.

    A nonzero term enters new tissue energy; the corresponding tissue mass
    therefore changes consistently with its independently measured density.
    """
    if unconditional_fraction != 0.0:
        return intake_kcal * unconditional_fraction
    return intake_kcal * fraction if intake_g_day >= onset_g_day else 0.0
