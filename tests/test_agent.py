import unittest
from meteorology_agent_skill import agent

class TestMeteorologyAgent(unittest.TestCase):
    def test_init(self):
        agent_instance = agent.MeteorologyAgent("Test Agent")
        self.assertEqual(agent_instance.name, "Test Agent")

    def test_get_weather(self):
        agent_instance = agent.MeteorologyAgent("Test Agent")
        weather_data = agent_instance.get_weather()
        self.assertIsInstance(weather_data, dict)
        self.assertIn("temperature", weather_data)
        self.assertIn("humidity", weather_data)

    def test_get_forecast(self):
        agent_instance = agent.MeteorologyAgent("Test Agent")
        forecast_data = agent_instance.get_forecast()
        self.assertIsInstance(forecast_data, dict)
        for day in ["day1", "day2", "day3", "day4", "day5"]:
            self.assertIn(day, forecast_data)

if __name__ == "__main__":
    unittest.main()
