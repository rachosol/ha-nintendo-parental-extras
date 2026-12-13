"""Binary sensors: game running and console in use."""

from __future__ import annotations

from homeassistant.components.binary_sensor import BinarySensorDeviceClass, BinarySensorEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.util import dt as dt_util

from . import ExtrasConfigEntry
from .entity import ExtrasEntity as _Base


class ExtrasEntity(_Base):
    _platform_domain = "binary_sensor"


async def async_setup_entry(
    hass: HomeAssistant, entry: ExtrasConfigEntry, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    entities: list[BinarySensorEntity] = []
    for console in entry.runtime_data.consoles.values():
        entities += [GameRunning(console, "game_running"), InUse(console, "in_use")]
    async_add_entities(entities)


class GameRunning(ExtrasEntity, BinarySensorEntity):
    """On while a known game is being played (usage reported in the last ~15 min)."""

    _attr_device_class = BinarySensorDeviceClass.RUNNING

    @property
    def is_on(self) -> bool:
        return self._console.tracker.game_running(dt_util.utcnow())


class InUse(ExtrasEntity, BinarySensorEntity):
    """On while the console's usage keeps going up (any software)."""

    @property
    def is_on(self) -> bool:
        return self._console.tracker.playing(dt_util.utcnow())

    @property
    def extra_state_attributes(self) -> dict:
        last = self._console.tracker.device_last_increase
        return {"last_activity": last.isoformat() if last else None}
