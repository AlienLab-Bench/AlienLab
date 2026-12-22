from alienlab.core.rules import rule


@rule('biology/kenyon_chromogen')
def chromogen(active, xgal=True, *, products=None):
    """Active beta-galactosidase produces blue X-gal product."""
    table = {'active': 'blue', 'inactive': 'white'} if products is None else products
    return table['active' if active and xgal else 'inactive']
