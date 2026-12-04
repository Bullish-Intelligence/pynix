"""The report after a switch: the closure diff and the unit line."""

from pathlib import Path

import pytest
from test_engine_support import TOP_NEW, TOP_OLD, Setup, basix_layer, make_setup

from pynix_engine import Plan, Result, Session, steps

UNITS_OUT = (
    "activating the configuration...\n"
    "stopping the following units: a.service\n"
    "restarting the following units: sshd.service, web.service\n"
    "starting the following units: x.service\n"
    "reloading the following units: y.service\n"
)
DIFF_CALL = ("nix", "store", "diff-closures", TOP_OLD, TOP_NEW)


@pytest.fixture
def s(tmp_path: Path) -> Setup:
    return make_setup(tmp_path)


def session(s: Setup) -> Session:
    return Session(basix_layer(s.world), s.ws, s.runner, s.clock, s.lines.append, {})


def test_changed_prints_the_first_lines_of_the_diff_indented(s: Setup) -> None:
    ansi = "\x1b[32mhello: 1.0 -> 2.0\x1b[0m"
    body = "\n".join([ansi] + [f"pkg{n}: 1 -> 2" for n in range(14)]) + "\n"
    s.runner.on(("nix", "store", "diff-closures"), Result(0, body))
    steps.report(session(s), Plan(unchanged=False, before=TOP_OLD), TOP_NEW)
    assert s.runner.ran(*DIFF_CALL)
    assert s.lines[0] == "system: changed"
    assert s.lines[1] == "  hello: 1.0 -> 2.0"
    assert len(s.lines) == 1 + 10 + 1
    assert s.lines[-1] == "  ... and 5 more"


def test_same_path_prints_the_same_line_and_runs_no_diff(s: Setup) -> None:
    steps.report(session(s), Plan(unchanged=False, before=TOP_NEW), TOP_NEW)
    assert s.lines == ["system: same as before"]
    assert not s.runner.ran("nix", "store")


def test_no_before_prints_no_system_line(s: Setup) -> None:
    steps.report(session(s), Plan(unchanged=False), TOP_NEW)
    assert s.lines == []
    assert not s.runner.ran("nix", "store")


def test_the_noun_follows_the_layer(s: Setup) -> None:
    s.runner.on(("nix", "store", "diff-closures"), Result(0, "a: 1 -> 2\n"))
    layer = basix_layer(s.world, noun="home")
    sess = Session(layer, s.ws, s.runner, s.clock, s.lines.append, {})
    steps.report(sess, Plan(unchanged=False, before=TOP_OLD), TOP_NEW)
    assert s.lines[0] == "home: changed"


def test_unit_lines_become_one_line(s: Setup) -> None:
    sess = session(s)
    sess.switch_out = UNITS_OUT
    steps.report(sess, Plan(unchanged=False), TOP_NEW)
    assert s.lines == [
        "units: stopping a.service; restarting sshd.service, web.service; starting x.service; reloading y.service"
    ]


def test_no_unit_lines_print_no_units_line(s: Setup) -> None:
    sess = session(s)
    sess.switch_out = "activating the configuration...\n"
    steps.report(sess, Plan(unchanged=False), TOP_NEW)
    assert s.lines == []


def test_a_failed_diff_prints_one_note_and_does_not_raise(s: Setup) -> None:
    s.runner.on(("nix", "store", "diff-closures"), Result(1, "error: boom\n"))
    sess = session(s)
    sess.switch_out = UNITS_OUT
    steps.report(sess, Plan(unchanged=False, before=TOP_OLD), TOP_NEW)
    assert s.lines[0] == "system: could not list what changed"
    assert s.lines[1].startswith("units: ")
    assert len(s.lines) == 2


def test_apply_prints_the_report_after_the_applied_line(s: Setup) -> None:
    s.runner.on(("nix", "store", "diff-closures"), Result(0, "hello: 1.0 -> 2.0\n"))
    s.runner.on((f"{TOP_NEW}/bin/switch-to-configuration", "test"), Result(0, UNITS_OUT))
    s.runner.on(("/run/wrappers/bin/sudo", f"{TOP_NEW}/bin/switch-to-configuration", "test"), Result(0, UNITS_OUT))
    s.git.staged = []
    assert s.engine().apply() == 0
    applied = s.lines.index("applied: the system runs, and its units are healthy")
    assert s.lines[applied + 1 : applied + 3] == ["system: changed", "  hello: 1.0 -> 2.0"]
    assert s.lines[applied + 3].startswith("units: stopping a.service")
    assert s.lines[-1] == "files: no changes to save"
