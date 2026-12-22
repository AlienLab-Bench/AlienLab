"""Physical source lines, not amplifier gains; equal weights within each listed group."""
from alienlab.core.rules import rule


@rule('physics/compton_source_lines')
def compton_source_lines(source, *, lines_keV={'Ba': (356.0,), 'Cs': (661.6,), 'Na': (511.0,)}):
    return tuple(lines_keV[source])
