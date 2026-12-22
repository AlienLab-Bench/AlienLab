from alienlab.core.rules import rule

@rule('chemistry/ps_storage_memory')
def ps_storage_memory(dry_hours, *, locking_strength=0., loss_per_hour=0.):
    """Wet and dried/redispersed spheres retain assembly competence in the source.

    A latent precursor accumulates continuously. It is invisible in the dispersed
    particles, but reduces independent lattice sites only after deposition.
    loss_per_hour adds a linear loss of assembly competence during dry storage.
    """
    import math
    precursor = locking_strength*dry_hours/(6+dry_hours)
    return {'precursor': precursor, 'order_multiplier': math.exp(-precursor)*(1-loss_per_hour*dry_hours)}
