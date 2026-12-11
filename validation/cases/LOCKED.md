# When each case was locked

The rule is that criteria are committed before they meet data. These three cases restate, at
repo scope, three gates of the cardiomyocyte layer. Their `pass_rule` text is the criterion from
`modules/cardiomyocyte/gates/gates.yaml`, which was committed in **468b0a3** on 2026-12-10
*before any gate was scored*; the scoring run finished afterwards, and the `result` and
`measured` fields were filled in from it.

| Case | Criterion locked in | Scored | Result |
|---|---|---|---|
| `ikr_block_prolongs_apd` | 468b0a3 (gate `t2_ikr_block`) | 2026-12-10 | PASS |
| `verapamil_is_safe_despite_herg_block` | 468b0a3 (gate `t2_verapamil_paradox`) | 2026-12-10 | FAIL |
| `cipa_risk_separation` | 468b0a3 (gate `t2_cipa_separation`) | 2026-12-10 | FAIL |

Two disclosures carried over from that gate file, both about Tier 1 gates not restated here: the
APD90 tolerance of 5% was chosen after seeing the model's 268 ms, and the 10 ms threshold for
"substantial" INaL shortening is our reading of the paper's wording, chosen before running. The
three cases above carry no such disclosure: their numbers are the published risk categories and
IC50 table.

Anything added to `cases/` from now on is locked with no `result` or `measured` field at all,
and a second commit fills them in after scoring.
