"""Activity tracking for Nintendo Switch consoles on stock firmware.

Nintendo's parental controls service reports, per console and per day, the
minutes each user played and the minutes per game. There is no "game running
now" signal. This module infers it: a game whose minutes went up since the
previous snapshot is being played, and it stays "running" for a grace window
because the console only uploads its usage every few minutes (about every
10 minutes while playing).

This module has no Home Assistant imports so it can be unit tested alone.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta

# The console uploads usage about every 10 min while playing; 15 min of grace
# keeps "running" steady between two uploads.
DEFAULT_WINDOW = timedelta(minutes=15)


@dataclass(frozen=True)
class GameUsage:
    """Minutes one player spent in one game today."""

    application_id: str
    name: str
    image_url: str | None
    minutes: int


@dataclass(frozen=True)
class PlayerUsage:
    """One user profile and their usage today."""

    player_id: str
    nickname: str
    image_url: str | None
    minutes: int
    games: tuple[GameUsage, ...] = ()


@dataclass(frozen=True)
class Snapshot:
    """What the parental controls service reports for one console."""

    day: str  # ISO date of the summary; "" if unknown
    device_minutes: int
    players: tuple[PlayerUsage, ...] = ()


@dataclass
class Activity:
    """The game and user seen last, and when their minutes last went up."""

    application_id: str | None = None
    name: str | None = None
    image_url: str | None = None
    player_id: str | None = None
    nickname: str | None = None
    player_image_url: str | None = None
    last_increase: datetime | None = None


@dataclass
class ActivityTracker:
    """Infers the running game and active user from successive snapshots."""

    window: timedelta = DEFAULT_WINDOW
    current: Activity = field(default_factory=Activity)
    device_last_increase: datetime | None = None
    _day: str | None = None
    _device_minutes: int | None = None
    _per_game: dict[tuple[str, str], int] = field(default_factory=dict)
    _per_player: dict[str, int] = field(default_factory=dict)
    _games_today: tuple[dict, ...] = ()

    def update(self, snap: Snapshot, now: datetime) -> bool:
        """Feed a new snapshot. Returns True when the activity changed."""
        before = (self.current.application_id, self.current.player_id,
                  self.current.last_increase, self.device_last_increase)
        self._games_today = _games_today(snap)

        new_day = self._day is not None and snap.day and snap.day != self._day
        first = self._device_minutes is None
        per_game = {(p.player_id, g.application_id): g.minutes
                    for p in snap.players for g in p.games}
        per_player = {p.player_id: p.minutes for p in snap.players}

        if not first and not new_day:
            if snap.device_minutes > (self._device_minutes or 0):
                self.device_last_increase = now
            best: tuple[int, PlayerUsage, GameUsage] | None = None
            for p in snap.players:
                for g in p.games:
                    delta = g.minutes - self._per_game.get((p.player_id, g.application_id), 0)
                    if delta > 0 and (best is None or delta > best[0]):
                        best = (delta, p, g)
            if best is not None:
                _, p, g = best
                self.current = Activity(
                    application_id=g.application_id, name=g.name, image_url=g.image_url,
                    player_id=p.player_id, nickname=p.nickname,
                    player_image_url=p.image_url, last_increase=now,
                )
                self.device_last_increase = now
            else:
                # Usage went up for a user but the per-game list did not (yet).
                for p in snap.players:
                    if p.minutes > self._per_player.get(p.player_id, 0):
                        if self.current.player_id != p.player_id:
                            self.current = Activity(
                                player_id=p.player_id, nickname=p.nickname,
                                player_image_url=p.image_url, last_increase=now,
                            )
                        else:
                            self.current.last_increase = now
                        self.device_last_increase = now
                        break

        # A new day (or the first snapshot) only sets the baseline.
        if snap.day:
            self._day = snap.day
        self._device_minutes = snap.device_minutes
        self._per_game = per_game
        self._per_player = per_player

        after = (self.current.application_id, self.current.player_id,
                 self.current.last_increase, self.device_last_increase)
        return after != before

    def playing(self, now: datetime) -> bool:
        """True while the last increase is within the grace window."""
        last = self.device_last_increase
        return last is not None and now - last <= self.window

    def game_running(self, now: datetime) -> bool:
        """True while a known game is being played."""
        return (self.playing(now) and self.current.application_id is not None
                and self.current.last_increase is not None
                and now - self.current.last_increase <= self.window)

    def active_player(self, now: datetime) -> Activity | None:
        """The user playing now, if any."""
        if (self.playing(now) and self.current.player_id is not None
                and self.current.last_increase is not None
                and now - self.current.last_increase <= self.window):
            return self.current
        return None

    @property
    def games_today(self) -> tuple[dict, ...]:
        """Games played today, most played first."""
        return self._games_today

    def restore(self, last: Activity) -> None:
        """Restore the last game seen (after a restart), never as running."""
        if last.application_id and self.current.application_id is None:
            self.current = Activity(
                application_id=last.application_id, name=last.name,
                image_url=last.image_url, player_id=last.player_id,
                nickname=last.nickname, player_image_url=last.player_image_url,
                last_increase=None,
            )


def _games_today(snap: Snapshot) -> tuple[dict, ...]:
    games: dict[str, dict] = {}
    for p in snap.players:
        for g in p.games:
            item = games.setdefault(g.application_id, {
                "application_id": g.application_id, "name": g.name,
                "image_url": g.image_url, "minutes": 0, "players": {},
            })
            item["minutes"] += g.minutes
            item["players"][p.nickname] = item["players"].get(p.nickname, 0) + g.minutes
    return tuple(sorted(games.values(), key=lambda x: (-x["minutes"], x["name"] or "")))
