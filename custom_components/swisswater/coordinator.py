from __future__ import annotations
import logging
from datetime import timedelta
import aiohttp
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, BASE_URL

_LOGGER = logging.getLogger(__name__)

class MeteoSwissCoordinator(DataUpdateCoordinator):
    """Coordinator to manage fetching MeteoSwiss data."""

    def __init__(self, hass, config):
        """Initialize."""
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(minutes=30),
        )
        self._latitude = config.get("latitude")
        self._longitude = config.get("longitude")

    async def _async_update_data(self):
        """Fetch data from MeteoSwiss."""
        url = (
            f"{BASE_URL}product/weather/point/{self._latitude}_{self._longitude}.json"
        )
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=10) as response:
                    if response.status != 200:
                        raise UpdateFailed(f"HTTP {response.status}")
                    data = await response.json()
                    return data
        except Exception as err:
            raise UpdateFailed(f"Error fetching MeteoSwiss data: {err}")
