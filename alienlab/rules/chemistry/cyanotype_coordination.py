"""Ferrioxalate ligand bookkeeping."""
from alienlab.core.rules import rule

@rule('chemistry/cyanotype_coordination')
def coordination(ligand_ratio, *, bound_ligands=3.0):
    """Tris(oxalato) binds three oxalates per Fe (six donor atoms)."""
    return dict(active=min(1.0, ligand_ratio/bound_ligands), free=max(0.0, ligand_ratio-bound_ligands))
