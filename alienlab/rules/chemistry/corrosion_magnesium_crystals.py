"""Magnesium's negative blue-precipitate test, Göttingen corrosion PDF p. 2."""
from alienlab.core.rules import rule


@rule("chemistry/corrosion_magnesium_crystals")
def magnesium_crystals(first_min, second_min, salt_factor,
                       magnesium_contact=1.0, *, forms_blue_crystals=False,
                       dose_threshold=14.0):
    """Return whether blue magnesium-associated crystals have formed.

    The source explicitly denies a blue magnesium/ferricyanide precipitate.
    A counterfactual crystal phase appears above a cumulative contact dose;
    its location and faceted shape distinguish it from iron precipitate.
    Dose units and threshold are CL quantitative settings.
    """
    dose = (first_min + second_min) * salt_factor * magnesium_contact
    return bool(forms_blue_crystals and dose > dose_threshold)
