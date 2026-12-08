"""The mock ruler (fogline.agents.mock_ruler): the stand-in for a live ruler in tests and mock runs."""

import copy
import dataclasses

from fogline import observation, worldgen
from fogline.agents import mock_ruler
from fogline.config import Config

CONFIG = Config()


def test_two_peoples_met_on_one_turn_are_each_greeted_once():
    """Review finding: the second greeting overwrote the first in memory, so one was sent again."""
    state = copy.deepcopy(worldgen.generate(CONFIG, 1))
    for other in ("ironhold", "saltreach"):
        state["civs"]["verdance"]["met"][other] = 0
        state["civs"][other]["met"]["verdance"] = 0
    decide = mock_ruler.make(CONFIG, "verdance", 1)
    seen = observation.observe(CONFIG, state, "verdance")

    def greetings(reply):
        return sorted(a["to"] for a in reply["actions"] if a["kind"] == "send_message")

    first = decide(seen, {})
    names = sorted(m["name"] for m in seen["met"])
    assert greetings(first) == names and sorted(first["memory"]["greeted"]) == names
    assert greetings(decide(seen, first["memory"])) == []


def test_a_greeting_cut_by_the_action_cap_is_not_counted_as_sent():
    """Review finding: a greeting dropped by the action cap was still stored as sent, so that people
    was never greeted."""
    config = dataclasses.replace(CONFIG, max_actions_per_turn=1)
    state = copy.deepcopy(worldgen.generate(config, 1))
    for other in ("ironhold", "saltreach"):
        state["civs"]["verdance"]["met"][other] = 0
        state["civs"][other]["met"]["verdance"] = 0
    seen = observation.observe(config, state, "verdance")
    reply = mock_ruler.make(config, "verdance", 1)(seen, {})
    sent = [a["to"] for a in reply["actions"] if a["kind"] == "send_message"]
    assert sorted(reply.get("memory", {}).get("greeted", [])) == sorted(sent)
