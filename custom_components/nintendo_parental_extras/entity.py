"""Base entity: attached to the console device of the core integration."""

from __future__ import annotations

from homeassistant.core import callback
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.entity import Entity
from homeassistant.util import slugify

from . import SIGNAL_UPDATE, ConsoleInfo


class ExtrasEntity(Entity):
    """An extras entity on a Nintendo console device."""

    # Set by each platform module (binary_sensor, sensor).
    _platform_domain: str = ""

    _attr_has_entity_name = True
    _attr_should_poll = False

    def __init__(self, console: ConsoleInfo, key: str) -> None:
        self._console = console
        self._attr_translation_key = key
        self._attr_unique_id = f"{console.device_id}_extras_{key}"
        # Link to the console device of the core integration (like helper
        # entities do). Repeating its identifier in device_info would create a
        # second device instead.
        self.device_entry = console.device_entry
        # Suggested ID from the console name ("switch_2_current_game"); without
        # it Home Assistant would use the config entry title. The registry
        # keeps whatever the user renames it to.
        if console.device_entry is not None and self._platform_domain:
            base = slugify(console.device_entry.name_by_user or console.device_entry.name or console.name)
            self.entity_id = f"{self._platform_domain}.{base}_{key}"

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self.async_on_remove(async_dispatcher_connect(self.hass, SIGNAL_UPDATE, self._handle_update))

    @callback
    def _handle_update(self) -> None:
        self.async_write_ha_state()
