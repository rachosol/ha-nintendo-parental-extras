"""Unit tests for the activity tracker (no Home Assistant needed)."""

import importlib.util
import pathlib
import sys
from datetime import datetime, timedelta, timezone

_p = pathlib.Path(__file__).parents[1] / "custom_components" / "nintendo_parental_extras" / "tracker.py"
_spec = importlib.util.spec_from_file_location("tracker", _p)
tracker = importlib.util.module_from_spec(_spec)
sys.modules["tracker"] = tracker
_spec.loader.exec_module(tracker)

T0 = datetime(2026, 12, 13, 15, 0, tzinfo=timezone.utc)
HW = ("04003F40232DE000", "Hyrule Warriors", "https://img/hw.jpg")
MK = ("0100152000022000", "Mario Kart 8 Deluxe", "https://img/mk.jpg")


def snap(day="2026-12-13", total=None, **players):
    """players: nick=[(game, minutes), ...]"""
    ps = []
    for nick, games in players.items():
        gs = tuple(tracker.GameUsage(g[0], g[1], g[2], m) for g, m in games)
        ps.append(tracker.PlayerUsage(f"id-{nick}", nick, f"https://img/{nick}.png", sum(m for _, m in games), gs))
    t = total if total is not None else sum(p.minutes for p in ps)
    return tracker.Snapshot(day, t, tuple(ps))


def test_first_snapshot_is_only_a_baseline():
    t = tracker.ActivityTracker()
    t.update(snap(RACHOGA=[(HW, 30)]), T0)
    assert not t.playing(T0)
    assert not t.game_running(T0)
    assert t.current.application_id is None


def test_increase_marks_game_and_user_running():
    t = tracker.ActivityTracker()
    t.update(snap(RACHOGA=[(HW, 30)]), T0)
    t.update(snap(RACHOGA=[(HW, 40)]), T0 + timedelta(minutes=10))
    now = T0 + timedelta(minutes=11)
    assert t.game_running(now)
    assert t.current.name == "Hyrule Warriors"
    assert t.active_player(now).nickname == "RACHOGA"


def test_running_ends_after_the_window():
    t = tracker.ActivityTracker()
    t.update(snap(RACHOGA=[(HW, 30)]), T0)
    t.update(snap(RACHOGA=[(HW, 40)]), T0 + timedelta(minutes=10))
    later = T0 + timedelta(minutes=10) + tracker.DEFAULT_WINDOW + timedelta(seconds=1)
    assert not t.game_running(later)
    assert t.active_player(later) is None
    assert t.current.name == "Hyrule Warriors"  # still the last game


def test_steady_between_uploads():
    t = tracker.ActivityTracker()
    t.update(snap(RACHOGA=[(HW, 30)]), T0)
    t.update(snap(RACHOGA=[(HW, 40)]), T0 + timedelta(minutes=10))
    t.update(snap(RACHOGA=[(HW, 40)]), T0 + timedelta(minutes=19))
    assert t.game_running(T0 + timedelta(minutes=19))
    t.update(snap(RACHOGA=[(HW, 50)]), T0 + timedelta(minutes=20))
    assert t.game_running(T0 + timedelta(minutes=34))


def test_switch_of_game_and_user():
    t = tracker.ActivityTracker()
    t.update(snap(RACHOGA=[(HW, 30)], RACHOSOL=[(MK, 5)]), T0)
    t.update(snap(RACHOGA=[(HW, 30)], RACHOSOL=[(MK, 15)]), T0 + timedelta(minutes=10))
    assert t.current.name == "Mario Kart 8 Deluxe"
    assert t.active_player(T0 + timedelta(minutes=10)).nickname == "RACHOSOL"


def test_new_day_resets_without_false_activity():
    t = tracker.ActivityTracker()
    t.update(snap(RACHOGA=[(HW, 55)]), T0)
    t.update(snap(day="2026-12-14", RACHOGA=[(HW, 3)]), T0 + timedelta(hours=10))
    assert not t.playing(T0 + timedelta(hours=10))
    t.update(snap(day="2026-12-14", RACHOGA=[(HW, 13)]), T0 + timedelta(hours=10, minutes=10))
    assert t.game_running(T0 + timedelta(hours=10, minutes=10))


def test_usage_without_game_list_counts_as_in_use():
    t = tracker.ActivityTracker()
    t.update(snap(RACHOGA=[]), T0)
    t.update(tracker.Snapshot("2026-12-13", 10, (tracker.PlayerUsage("id-RACHOGA", "RACHOGA", None, 10),)),
             T0 + timedelta(minutes=10))
    now = T0 + timedelta(minutes=10)
    assert t.playing(now)
    assert not t.game_running(now)  # no game known yet
    assert t.active_player(now).nickname == "RACHOGA"


def test_device_total_only():
    t = tracker.ActivityTracker()
    t.update(tracker.Snapshot("2026-12-13", 0), T0)
    t.update(tracker.Snapshot("2026-12-13", 5), T0 + timedelta(minutes=5))
    assert t.playing(T0 + timedelta(minutes=5))
    assert t.active_player(T0 + timedelta(minutes=5)) is None


def test_games_today_sorted_and_per_player():
    t = tracker.ActivityTracker()
    t.update(snap(RACHOGA=[(HW, 30), (MK, 10)], RACHOSOL=[(MK, 25)]), T0)
    g = t.games_today
    assert [x["name"] for x in g] == ["Mario Kart 8 Deluxe", "Hyrule Warriors"]
    assert g[0]["minutes"] == 35 and g[0]["players"] == {"RACHOGA": 10, "RACHOSOL": 25}


def test_restore_keeps_last_game_but_not_running():
    t = tracker.ActivityTracker()
    t.restore(tracker.Activity(application_id=HW[0], name=HW[1], image_url=HW[2], nickname="RACHOGA"))
    assert t.current.name == "Hyrule Warriors"
    assert not t.game_running(T0)
