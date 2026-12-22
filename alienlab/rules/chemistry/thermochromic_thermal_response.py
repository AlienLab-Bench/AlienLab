"""Phase conversion and latent populations under the actual temperature history."""
from alienlab.core.rules import rule


@rule('chemistry/thermochromic_thermal_response')
def thermal_response(temperature_C, transition_C, histories, *, transition_halfwidth_C=1.0):
    """Resolve a uniform transition interval, including partial heating/cooling.

    Each part of that interval converts at its own temperature. A locked site
    appears on its first cooling return, a wash isomer on its second, and a chain
    site on its first heating. Separate histories start when each intermediate
    creates its latent population. No qualification-protocol temperature is used.
    The returned triples are unconverted planar/tetrahedral/converted fractions.
    """
    def hot(t):
        return min(1.0, max(0.0, (t-transition_C+transition_halfwidth_C) /
                            (2*transition_halfwidth_C)))

    result = {'hot_fraction': hot(temperature_C)}
    for phase, temperatures in histories.items():
        fractions = [hot(t) for t in temperatures]
        # Thresholds between consecutive observed fractions all share a history;
        # integrate their exact widths rather than discretizing the material.
        knots = sorted({0.0, 1.0, *fractions})
        populations = [0.0, 0.0, 0.0]
        complete_cycles = len(temperatures)
        for low, high in zip(knots, knots[1:]):
            level = (low+high)/2
            previous_hot = False
            heated = False
            returns = 0
            for fraction in fractions:
                is_hot = fraction >= level
                heated = heated or is_hot
                returns += previous_hot and not is_hot
                previous_hot = is_hot
            converted = heated if phase == 'C' else returns >= (2 if phase == 'I' else 1)
            index = 2 if converted else int(hot(temperature_C) >= level)
            populations[index] += high-low
            complete_cycles = min(complete_cycles, returns)
        result[phase] = populations
        if phase == 'L':
            result['cycles'] = complete_cycles
            result['has_heated'] = max(fractions) > 0
    return result
