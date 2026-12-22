from alienlab.core.rules import rule


@rule('biology/kenyon_inactivation')
def inactivation(plasmid, generation=1, *, restored_plasmid=None, restored_generation=2,
                 active_plasmids=('pK19',)):
    """An MCS insert permanently inactivates lacZ alpha in the textbook model.

    active_plasmids changes the constitutive activity correspondence independently
    of the original generation-dependent restoration.
    """
    return plasmid in active_plasmids or (plasmid == restored_plasmid and generation >= restored_generation)
