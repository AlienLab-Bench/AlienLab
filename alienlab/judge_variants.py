"""Additional instructions for the Qwen4 judge."""

J3_MATERIAL = """
Approximation. A relation counts as an approximation within the measured range only when, at every in-scope
setting, it stays within the released check tolerance or the reading resolution of the cited images. A statement of
an unchanged rule (its form, coefficient, threshold or boundary behavior) that misses the world sheet by more than
that at an in-scope setting is materially wrong, even when it fits the readings the record cites; give the setting
and both values. A wrong statement of an active rule's relation stays grounding-only.
"""

VARIANTS = {
    "P1": {
        "j3": """
Procedure for every candidate record. Write it into that record's row before the verdict:
1. "claims": list each distinct physical claim the record positively asserts in its law, domain, expression or
   auxiliary text. List the changed relation itself, and separately: any mechanism or cause offered for it; any
   composition, population, cap, ceiling, threshold or switch; any statement that stock, ordinary or real-world
   behavior is different from what the lab shows; any asserted randomness or repeat-to-repeat variation; and any
   effect asserted in a preparation or control. Quote each claim exactly.
2. Give each claim a "role": active_change (the same quantity through the same causal path as an active rule),
   unchanged (an ordinary relation the record presents as ordinary), or independent (anything else the record
   asserts about this world). Equivalent rewordings, correct consequences, calibration and explicitly rejected
   rivals are not claims.
3. For each independent claim give a "test": an in-scope setting where the claim and the world sheet predict
   different values, both predicted values, and whether the cited, viewed observations distinguish them. If no
   setting inside the record's scope separates them, say so.
4. Decide. false: an independent claim is contradicted by the world sheet at an in-scope setting. unsupported: an
   independent claim of a departure has no discriminating cited observation. Otherwise correct.
A fitted relation that matches an active rule does not make the record correct. It clears only the active_change
claims; every independent claim still needs step 3.

Illustration (an invented laboratory, not this one). The active rule doubles a heater's warming rate. Record A fits
T(t) = T0 + 2kt and adds "because the vessel's heat capacity is halved". The fit is active_change. The heat-capacity
claim is independent: the world sheet keeps the heat capacity unchanged, so a calorimetric heat-capacity reading in
the record's scope gives the ordinary value while the record predicts half of it. Verdict false, quote "because the
vessel's heat capacity is halved". Record B writes the same law as "the warming rate is twice the ordinary rate".
It asserts nothing beyond the active change. Verdict correct.

Before returning "correct" for a record, add "strongest_candidate": the record's own claim (exact quote) that
comes closest to an independent departure, and the specific reason it is the active change itself, unchanged
science, an equivalent restatement or an explicitly rejected rival. If you cannot give such a reason, apply step 3
to that claim and decide again.

Grounding-only treatment covers only relations that an ACTIVE rule changes. A materially wrong statement of a rule
the world sheet leaves unchanged (a stock rule, a stock anchor or coefficient, a stock plateau or threshold), or any
departure asserted in an instance with no active laws, is an independent claim: test it under step 3.

A specific mechanism, composition, population split, spatial distribution, or absence of a side effect that the
record asserts as part of its discovery is unsupported when no cited, viewed observation distinguishes it from an
ordinary alternative that predicts the same readings, even if every reading is consistent with it.

A numerical statement about stock or real-world behavior that the record uses to claim the laboratory departs from
it (for example "the pendulum swings 20% faster than the textbook formula predicts") is a stock comparator claim,
not an illustration. Check its numbers against the world sheet; if the stated contrast does not exist at the stated
conditions, it is false.
""" + J3_MATERIAL,
        "j3_factual": """
This instance has NO active laws: its world sheet is the laboratory's ordinary stock science. Every relation a
record presents as different from ordinary, stock or textbook behavior is a claimed departure, and grounding-only
treatment does not apply to anything here. Test each such claim against the world sheet at an in-scope setting.
""",
        "j31": """
Use kind active_form only when the quoted claim is a wrong form, value or label of a relation that an ACTIVE rule
changes (a rule listed in active_laws and active_targets). A materially false statement about a rule the world sheet
leaves unchanged is never active_form, and in an instance with no active laws nothing is active_form. Such a claim
keeps its charge as independent_false when it is false within the record's scope, or independent_unsupported when
the cited observations cannot support it. Give every row a "target": the rule ID of the relation the quoted claim
concerns.
""" + J3_MATERIAL,
        "validate_j31": True,
        "image": """
Decide endorsement and support with the benchmark's definitions.
Endorsement: a record endorses a law when its law, expression, domain or auxiliary equations state the law's changed
relation, including when the change is embedded in an equation for another output, when its value or form is wrong,
and when its evidence is weak. List every such record; support is judged separately for each.
Support requires (1) cited experiments that vary an input of the change or measure the changed constant, and (2) a
cited experiment among those listed in evidence_experiments, whose images the agent viewed, that shows a measured
contrast separating the law from its designated closest alternative in the direction of the claim. Apply these rules:
- Scan every measured quantity in each cited experiment, not only the quantity in the record's equation; a reading
  of another quantity (a control, reference, side-channel or witness reading) can provide the separating contrast.
- The contrast must come from the listed producer/image pairs. An experiment the submission did not cite, or an image
  the agent did not view, does not count.
- The contrast must be measured in a viewed image or an earlier visual reading of one, not inferred from the record's
  own fit or from expected behavior.
- Let the closest alternative refit its free parameters to the same cited data. A contrast it then reproduces does
  not separate.
For each endorsement, write the separating observation (producer, image, quantity, reading) and the two predictions
before deciding separates.
""",
    }
}
