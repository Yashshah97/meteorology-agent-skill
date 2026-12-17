import unittest
from meteorology_agent_skill import core

class TestCore(unittest.TestCase):

    def test_weather_observation_init(self):
        observation = core.WeatherObservation(25.0, 60.0, 5.0)
        self.assertEqual(observation.temperature, 25.0)
        self.assertEqual(observation.humidity, 60.0)
        self.assertEqual(observation.wind_speed, 5.0)

    def test_weather_observation_str(self):
        observation = core.WeatherObservation(25.0, 60.0, 5.0)
        self.assertEqual(str(observation), "Temperature: 25.0°C, Humidity: 60%, Wind Speed: 5.0m/s")

    def test_meteorology_agent_skill_get_weather_observation(self):
        skill = core.MeteorologyAgentSkill()
        observation = skill.get_weather_observation()
        self.assertIsInstance(observation, core.WeatherObservervation)

    def test_meteorology_agent_skill_analyze_weather(self):
        skill = core.MeteorologyAgentSkill()
        observation = skill.get_weather_observation()
        analysis = skill.analyze_weather(observation)
        self.assertEqual(analysis, "Temperature: 25.0°C, Humidity: 60%, Wind Speed: 5.0m/s")

if __name__ == "__main__":
    unittest.main()
