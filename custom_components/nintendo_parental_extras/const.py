"""Constants for Nintendo Switch parental controls extras."""

from datetime import timedelta

DOMAIN = "nintendo_parental_extras"
CORE_DOMAIN = "nintendo_parental_controls"
# Only reads data the core integration already holds in memory; no API calls.
SCAN_INTERVAL = timedelta(seconds=30)
NONE_STATE = "none"
