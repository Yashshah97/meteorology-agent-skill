"""
Meteorology AI Agent Skill - Main Domain Logic

This module contains the core logic of the Meteorology AI Agent Skill.
It provides public entry points for discovering and invoking the skill.

Classes:
    WeatherObservation: Represents a weather observation with attributes and methods.
    MeteorologyAgentSkill: The main class implementing the domain logic.
"""

class WeatherObservation:
    """Represents a weather observation."""
    
    def __init__(self, temperature, humidity, wind_speed):
        """
        Initializes a new instance of WeatherObservation.

        Args:
            temperature (float): Temperature in degrees Celsius.
            humidity (float): Humidity as a percentage.
            wind_speed (float): Wind speed in meters per second.
        """
        self.temperature = temperature
        self.humidity = humidity
        self.wind_speed = wind_speed

    def __str__(self):
        """Returns a string representation of the weather observation."""
        return f"Temperature: {self.temperature}°C, Humidity: {self.humidity}%, Wind Speed: {self.wind_speed}m/s"


class MeteorologyAgentSkill:
    """The main class implementing the domain logic."""

    def __init__(self):
        """
        Initializes a new instance of MeteorologyAgentSkill.
        """
        pass

    def get_weather_observation(self):
        """
        Retrieves and returns the current weather observation.

        Returns:
            WeatherObservation: The current weather observation.
        """
        # Simulate retrieving weather data from an external source
        temperature = 25.0
        humidity = 60.0
        wind_speed = 5.0

        return WeatherObservation(temperature, humidity, wind_speed)

    def analyze_weather(self, observation):
        """
        Analyzes the given weather observation and returns a summary.

        Args:
            observation (WeatherObservation): The weather observation to analyze.

        Returns:
            str: A summary of the analyzed weather observation.
        """
        return f"Temperature: {observation.temperature}°C, Humidity: {observation.humidity}%, Wind Speed: {observation.wind_speed}m/s"

# Example usage
if __name__ == "__main__":
    skill = MeteorologyAgentSkill()
    observation = skill.get_weather_observation()
    print(observation)
    analysis = skill.analyze_weather(observation)
    print(analysis)
