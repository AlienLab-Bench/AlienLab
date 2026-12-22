"""Stomatal response to a continuous dark interval."""
from alienlab.core.rules import rule


@rule("biology/stomata_dark")
def dark_fraction(dark_hours, *, reopen_after_h=float("inf"), reopened_fraction=0.8):
    """Textbook: stomata remain closed in darkness, regardless of duration."""
    return 0.0 if dark_hours < reopen_after_h else reopened_fraction
