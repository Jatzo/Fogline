"""The guard against live model calls in tests (conftest.no_live_calls)."""

import subprocess

import conftest
import pytest


@pytest.fixture(scope="module")
def module_fixture_run():
    """What a module fixture sees as subprocess.run."""
    return subprocess.run


def test_module_fixtures_run_under_the_guard(module_fixture_run):
    """Review finding: the guard was function-scoped, so module and session fixtures ran without it."""
    assert module_fixture_run is conftest._guarded


def test_the_guard_refuses_claude():
    with pytest.raises(pytest.fail.Exception, match="live call"):
        subprocess.run(["claude", "-p", "hello"])
