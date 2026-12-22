"""Visible colour family of oxygen against a white background."""
from alienlab.core.rules import rule


@rule("chemistry/gas_identification_oxygen_colour")
def colour(*, family="colorless"):
    """Textbook oxygen is colorless; family can be replaced by amber."""
    return family
