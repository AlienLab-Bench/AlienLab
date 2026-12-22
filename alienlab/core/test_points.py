"""Assemble the public inputs for a private comparison."""


def with_controls(suite, defaults, *, by_quantity=None):
    """Apply the lab's protocol settings, retaining each explicit point value."""
    for groups in suite.values():
        for tests in groups.values():
            for test in tests:
                settings = defaults
                if by_quantity and test["quantity"] in by_quantity:
                    settings = defaults | by_quantity[test["quantity"]]
                test["points"] = [settings | point for point in test["points"]]
    return suite
