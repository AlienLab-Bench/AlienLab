"""Weight supplying the static spring-force reference."""
from alienlab.core.rules import rule


@rule("physics/centripetal_gravity")
def weight(mass_kg, *, g=9.8):
    """Weight in N; textbook local gravitational acceleration is 9.8 m/s²."""
    return mass_kg * g
