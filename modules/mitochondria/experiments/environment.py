"""Environments a patient is tested in. A goal such as "95% in the healthy range through every stress scenario" needs all of
them; only the ones an engine can run are marked implemented, and `mito ready` reports the rest as missing."""

SCENARIOS = {
    "state3_standard": {"implemented": True, "what": "ADP 1.3 mM, Pi 10 mM, pH 7.1, K 150 mM, O2 26 uM, pyruvate 5 mM + malate 2 mM"},
    "resting_state4": {"implemented": False, "what": "no ADP: engines currently run state 3 only"},
    "low_oxygen": {"implemented": False, "what": "O2 fixed at 26 uM in every engine"},
    "high_energy_demand": {"implemented": False, "what": "ADP beyond 1.3 mM / ATP demand sweep"},
}
