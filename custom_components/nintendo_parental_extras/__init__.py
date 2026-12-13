"""Nintendo Switch parental controls extras.

Adds "game running", "current game", "active user" and "games today" to the
consoles of the core ``nintendo_parental_controls`` integration. It reads the
data that integration already keeps in memory (no second login, no extra API
calls), so it depends on its internals: ``entry.runtime_data.api.devices``.
If those change, setup fails with a clear log line and nothing else breaks.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
import logging
from typing import Any

from homeassistant.config_entries import ConfigEntry, ConfigEntryState
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.dispatcher import async_dispatcher_send
from homeassistant.helpers.event import async_track_time_interval
from homeassistant.util import dt as dt_util

from .const import CORE_DOMAIN, DOMAIN, SCAN_INTERVAL
from .tracker import ActivityTracker, GameUsage, PlayerUsage, Snapshot

_LOGGER = logging.getLogger(__name__)
PLATFORMS = [Platform.BINARY_SENSOR, Platform.SENSOR]
SIGNAL_UPDATE = f"{DOMAIN}_update"


@dataclass
class ConsoleInfo:
    """A console of the core integration and its tracker."""

    device_id: str
    name: str
    model: str
    tracker: ActivityTracker = field(default_factory=ActivityTracker)
    last_sync: float | None = None
    device_entry: dr.DeviceEntry | None = None


@dataclass
class ExtrasData:
    """Runtime data of the extras entry."""

    consoles: dict[str, ConsoleInfo] = field(default_factory=dict)


type ExtrasConfigEntry = ConfigEntry[ExtrasData]


def _core_devices(hass: HomeAssistant) -> list[Any]:
    """Return the pynintendoparental Device objects of every loaded core entry."""
    devices: list[Any] = []
    for entry in hass.config_entries.async_entries(CORE_DOMAIN):
        if entry.state is not ConfigEntryState.LOADED:
            continue
        coordinator = getattr(entry, "runtime_data", None)
        api = getattr(coordinator, "api", None)
        found = getattr(api, "devices", None)
        if not isinstance(found, dict):
            raise RuntimeError(
                "nintendo_parental_controls no longer exposes runtime_data.api.devices; "
                "this version of the extras is not compatible with this Home Assistant"
            )
        devices.extend(found.values())
    return devices


def _core_device_entry(hass: HomeAssistant, device_id: str) -> dr.DeviceEntry | None:
    """The console's device as registered by the core integration.

    Matched through the core config entries: an entity of another integration
    that only repeats the identifier would get a duplicate device.
    """
    registry = dr.async_get(hass)
    for entry in hass.config_entries.async_entries(CORE_DOMAIN):
        for device in dr.async_entries_for_config_entry(registry, entry.entry_id):
            if (CORE_DOMAIN, device_id) in device.identifiers:
                return device
    return None


def snapshot_from_device(device: Any) -> Snapshot:
    """Build a tracker snapshot from a pynintendoparental Device."""
    summaries = getattr(device, "daily_summaries", None) or []
    day = summaries[0].get("date", "") if summaries and isinstance(summaries[0], dict) else ""
    players = []
    for p in getattr(device, "players", []) or []:
        games = tuple(
            GameUsage(
                application_id=str(u.application.application_id),
                name=u.application.name,
                image_url=getattr(u.application, "image_url", None),
                minutes=int(u.playing_time or 0),
            )
            for u in (getattr(p, "apps", None) or [])
            if getattr(u, "application", None) is not None
        )
        players.append(PlayerUsage(
            player_id=str(p.player_id),
            nickname=getattr(p, "nickname", None) or "",
            image_url=getattr(p, "player_image", None),
            minutes=int(getattr(p, "playing_time", 0) or 0),
            games=games,
        ))
    return Snapshot(day=day, device_minutes=int(device.today_playing_time or 0), players=tuple(players))


async def async_setup_entry(hass: HomeAssistant, entry: ExtrasConfigEntry) -> bool:
    """Set up the extras for every console of the core integration."""
    try:
        devices = _core_devices(hass)
    except RuntimeError as err:
        _LOGGER.error("%s", err)
        return False
    if not devices:
        raise ConfigEntryNotReady("nintendo_parental_controls is not loaded yet")

    data = ExtrasData()
    for d in devices:
        data.consoles[d.device_id] = ConsoleInfo(
            device_id=d.device_id, name=d.name, model=d.model,
            device_entry=_core_device_entry(hass, d.device_id),
        )
    entry.runtime_data = data

    @callback
    def _refresh(now: datetime | None = None) -> None:
        try:
            current = {d.device_id: d for d in _core_devices(hass)}
        except RuntimeError as err:
            _LOGGER.error("%s", err)
            return
        moment = dt_util.utcnow()
        for device_id, console in data.consoles.items():
            device = current.get(device_id)
            if device is None:
                continue
            console.last_sync = device.last_sync
            try:
                console.tracker.update(snapshot_from_device(device), moment)
            except (AttributeError, TypeError, ValueError) as err:
                _LOGGER.warning("Could not read usage of %s: %s", console.name, err)
        async_dispatcher_send(hass, SIGNAL_UPDATE)

    _refresh()
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(async_track_time_interval(hass, _refresh, SCAN_INTERVAL))
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ExtrasConfigEntry) -> bool:
    """Unload the extras."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
