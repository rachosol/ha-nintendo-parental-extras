"""Sensors: current game, last game, active user and games played today."""

from __future__ import annotations

from typing import Any

from homeassistant.components.sensor import SensorEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.restore_state import RestoreEntity
from homeassistant.util import dt as dt_util

from . import ExtrasConfigEntry
from .const import NONE_STATE
from .entity import ExtrasEntity as _Base
from .tracker import Activity


class ExtrasEntity(_Base):
    _platform_domain = "sensor"


async def async_setup_entry(
    hass: HomeAssistant, entry: ExtrasConfigEntry, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    entities: list[SensorEntity] = []
    for console in entry.runtime_data.consoles.values():
        entities += [
            CurrentGame(console, "current_game"),
            CurrentGameId(console, "current_game_id"),
            LastGame(console, "last_game"),
            ActivePlayer(console, "active_player"),
            GamesToday(console, "games_today"),
        ]
    async_add_entities(entities)


class CurrentGame(ExtrasEntity, SensorEntity):
    """Name of the game being played, or "none"."""

    @property
    def native_value(self) -> str:
        t = self._console.tracker
        return (t.current.name or NONE_STATE) if t.game_running(dt_util.utcnow()) else NONE_STATE

    @property
    def entity_picture(self) -> str | None:
        t = self._console.tracker
        return t.current.image_url if t.game_running(dt_util.utcnow()) else None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        t = self._console.tracker
        if not t.game_running(dt_util.utcnow()):
            return {}
        c = t.current
        return {
            "application_id": c.application_id,
            "image_url": c.image_url,
            "player": c.nickname,
            "player_image_url": c.player_image_url,
            "last_activity": c.last_increase.isoformat() if c.last_increase else None,
        }


class CurrentGameId(ExtrasEntity, SensorEntity):
    """Title ID (16 hex digits) of the game being played, or "none"."""

    @property
    def native_value(self) -> str:
        t = self._console.tracker
        running = t.game_running(dt_util.utcnow())
        return (t.current.application_id or NONE_STATE).upper() if running else NONE_STATE


class LastGame(ExtrasEntity, SensorEntity, RestoreEntity):
    """The last game seen, kept across restarts."""

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        last = await self.async_get_last_state()
        if last and last.state not in (None, "unknown", "unavailable", NONE_STATE):
            a = last.attributes
            self._console.tracker.restore(Activity(
                application_id=a.get("application_id"), name=last.state,
                image_url=a.get("image_url"), player_id=a.get("player_id"),
                nickname=a.get("player"), player_image_url=a.get("player_image_url"),
            ))
            self._restored_at = a.get("last_played")
        else:
            self._restored_at = None

    @property
    def native_value(self) -> str | None:
        return self._console.tracker.current.name

    @property
    def entity_picture(self) -> str | None:
        return self._console.tracker.current.image_url

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        c = self._console.tracker.current
        last = c.last_increase.isoformat() if c.last_increase else getattr(self, "_restored_at", None)
        return {
            "application_id": c.application_id,
            "image_url": c.image_url,
            "player": c.nickname,
            "player_id": c.player_id,
            "player_image_url": c.player_image_url,
            "last_played": last,
        }


class ActivePlayer(ExtrasEntity, SensorEntity):
    """Nickname of the user playing now, or "none"."""

    @property
    def native_value(self) -> str:
        a = self._console.tracker.active_player(dt_util.utcnow())
        return (a.nickname or NONE_STATE) if a else NONE_STATE

    @property
    def entity_picture(self) -> str | None:
        a = self._console.tracker.active_player(dt_util.utcnow())
        return a.player_image_url if a else None


class GamesToday(ExtrasEntity, SensorEntity):
    """Number of games played today; the list is in the "games" attribute."""

    _attr_native_unit_of_measurement = None

    @property
    def native_value(self) -> int:
        return len(self._console.tracker.games_today)

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        return {"games": list(self._console.tracker.games_today)}
