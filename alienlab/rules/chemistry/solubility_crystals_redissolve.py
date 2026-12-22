"""Recrystallized sodium chloride redissolves without changing its identity."""
from alienlab.core.rules import rule


@rule("chemistry/solubility_crystals_redissolve")
def trapped(dry_mass_g, initial_ratio, *, persistent_hydrate=False,
            threshold_ratio=0.25, trapped_fraction=0.4, soluble_fraction=1.0):
    """Return trapped dry mass; simple soluble_fraction omits concentration gating."""
    if soluble_fraction != 1.0:
        return dry_mass_g * (1.0 - soluble_fraction)
    return dry_mass_g * trapped_fraction if persistent_hydrate and initial_ratio >= threshold_ratio else 0.0
