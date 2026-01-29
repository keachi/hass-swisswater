from __future__ import annotations
from homeassistant.components.weather import (
    WeatherEntity,
    WeatherEntityFeature,
)
from homeassistant.const import TEMP_CELSIUS, LENGTH_MILLIMETERS, SPEED_KILOMETERS_PER_HOUR
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([MeteoSwissWeather(coordinator, entry.data)], True)


class MeteoSwissWeather(CoordinatorEntity, WeatherEntity):
    """Representation of MeteoSwiss current and forecast weather."""

    _attr_native_temperature_unit = TEMP_CELSIUS
    _attr_native_precipitation_unit = LENGTH_MILLIMETERS
    _attr_native_wind_speed_unit = SPEED_KILOMETERS_PER_HOUR
    _attr_supported_features = (
        WeatherEntityFeature.FORECAST_HOURLY | WeatherEntityFeature.FORECAST_DAILY
    )

    def __init__(self, coordinator, config):
        super().__init__(coordinator)
        self._attr_name = "MeteoSwiss Weather"
        self._latitude = config.get("latitude")
        self._longitude = config.get("longitude")

    @property
    def condition(self):
        data = self.coordinator.data or {}
        return data.get("current_condition")

    @property
    def native_temperature(self):
        data = self.coordinator.data or {}
        return data.get("temperature")

    @property
    def native_wind_speed(self):
        data = self.coordinator.data or {}
        return data.get("wind_speed")

    @property
    def native_pressure(self):
        data = self.coordinator.data or {}
        return data.get("pressure")

    @property
    def humidity(self):
        data = self.coordinator.data or {}
        return data.get("humidity")

    async def async_forecast_daily(self):
        """Return daily forecast if available."""
        data = self.coordinator.data or {}
        return data.get("forecast_daily", [])
