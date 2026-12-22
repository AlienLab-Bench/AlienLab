"""Where already-reduced formazan remains after rehydration."""
from alienlab.core.rules import rule

@rule("biology/photoblastism_ttz_location")
def location(rehydrate_minutes, *, destinations=None):
    """Insoluble formazan remains in the embryo. Relocation conserves pigment."""
    if destinations is None:
        destinations = {"initial": "embryo", "rehydrated": "embryo"}
    return destinations["rehydrated" if rehydrate_minutes >= 10 else "initial"]
