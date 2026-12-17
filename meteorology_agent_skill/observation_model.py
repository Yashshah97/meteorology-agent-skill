"""
Data model representing weather station observations.

This module defines the structure of a single observation made by a weather station,
including its attributes and their data types.
"""

class Observation:
    """
    Represents a single observation made by a weather station.

    Attributes:
        timestamp (float): The time at which the observation was made, in seconds since the Unix epoch.
        temperature (float): The air temperature at the time of observation, in degrees Celsius.
        humidity (float): The relative humidity at the time of observation, as a percentage.
        wind_speed (float): The wind speed at the time of observation, in meters per second.
        wind_direction (float): The direction from which the wind is blowing, in degrees clockwise from north.
    """

    def __init__(self, timestamp: float, temperature: float, humidity: float, wind_speed: float, wind_direction: float):
        """
        Initializes an Observation instance.

        Args:
            timestamp (float): The time at which the observation was made, in seconds since the Unix epoch.
            temperature (float): The air temperature at the time of observation, in degrees Celsius.
            humidity (float): The relative humidity at the time of observation, as a percentage.
            wind_speed (float): The wind speed at the time of observation, in meters per second.
            wind_direction (float): The direction from which the wind is blowing, in degrees clockwise from north.
        """
        self.timestamp = timestamp
        self.temperature = temperature
        self.humidity = humidity
        self.wind_speed = wind_speed
        self.wind_direction = wind_direction

    def __repr__(self):
        return f"Observation(timestamp={self.timestamp}, temperature={self.temperature}, humidity={self.humidity}, wind_speed={self.wind_speed}, wind_direction={self.wind_direction})"

# Example usage:
observation = Observation(1643723400, 20.5, 60, 10.2, 270)
print(observation)  # Output: Observation(timestamp=1643723400, temperature=20.5, humidity=60, wind_speed=10.2, wind_direction=270)
