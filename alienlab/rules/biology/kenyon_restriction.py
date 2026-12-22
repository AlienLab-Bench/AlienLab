from alienlab.core.rules import rule


@rule('biology/kenyon_restriction')
def restriction(length_bp, sites, enzyme, recombinant=False, *, junction_sites=None):
    """Circular restriction fragments; textbook recognition follows the supplied map."""
    cuts = list(sites)
    if recombinant and junction_sites:
        cuts += junction_sites.get(enzyme, [])
    cuts = sorted(set(cuts))
    if not cuts:
        return [length_bp]
    return sorted(b - a for a, b in zip(cuts, cuts[1:] + [cuts[0] + length_bp]))
