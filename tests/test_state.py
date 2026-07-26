#!/bin/python

#!/bin/python

from recon.core.state import StateManager


def test_checkpoint():

    state = StateManager("run/state/test.json")

    state.set_current_task("dns")
    state.mark_complete("dns")
    state.save()

    loaded = StateManager("run/state/test.json")
    loaded.load()

    assert loaded.state["completed"] == ["dns"]
    assert loaded.state["current_task"] is None
