"""Interior cracks ordinarily remain after the ice has thawed."""
from alienlab.core.rules import rule


@rule("earth_space/freeze_weathering_healing")
def retained_damage(cycles, groove_fraction, crack_depth_fraction,
                    water_fraction=1.0, thaw_fraction=1.0, *,
                    healing_fraction=0.0):
    """Return retention, healed interior depth, damage and breaking force.

    The source describes thawed porous bricks becoming weak and crumbly.
    The laboratory's public model assigns an intact breaking force of 100 kN
    and divides it by one plus the retained number of wet cycles. The
    remaining ligament uses the rectangular section-modulus scaling bh²/6
    (Gere & Goodno, Mechanics of Materials, flexure formula), as a net-section
    approximation for the cracked block.
    """
    retention = 1.0 - healing_fraction * thaw_fraction
    damage = cycles * water_fraction * retention
    interior = groove_fraction + (crack_depth_fraction - groove_fraction) * retention
    return {"retained_fraction": retention, "retained_damage": damage,
            "internal_depth_fraction": interior,
            "strength_kN": 100.0 * (1.0 - interior)**2 / (1.0 + damage)}
