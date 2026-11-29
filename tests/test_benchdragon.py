import pytest
import game.benchdragon as mod

CASES = [
    ("bdg_constraint_substep", (1,)),
    ("bdg_hinge_cascade", (1,)),
    ("bdg_head_broadcast", (1,)),
    ("bdg_chain_sweep", (1,)),
    ("bdg_trail_unbind", (1,)),
    ("bdg_beat_replay", (1,)),
    ("load_benchdragon", (1,)),
    ("build_benchdragon", (1,)),
    ("step_benchdragon", (1,)),
    ("validate_benchdragon", (1,)),
    ("metrics_benchdragon", (1,)),
    ("audit_benchdragon", (1,)),
    ("fallback_benchdragon", (1,)),
    ("determinism_benchdragon", (1,)),
    ("replay_benchdragon", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
