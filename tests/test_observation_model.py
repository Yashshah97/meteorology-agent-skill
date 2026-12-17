import unittest
from meteorology_agent_skill import observation_model

class TestObservationModel(unittest.TestCase):
    def test_observation_init(self):
        observation = observation_model.Observation(1643723400, 20.5, 60, 10.2, 270)
        self.assertEqual(observation.timestamp, 1643723400)
        self.assertEqual(observation.temperature, 20.5)
        self.assertEqual(observation.humidity, 60)
        self.assertEqual(observation.wind_speed, 10.2)
        self.assertEqual(observation.wind_direction, 270)

    def test_observation_repr(self):
        observation = observation_model.Observation(1643723400, 20.5, 60, 10.2, 270)
        expected_repr = "Observation(timestamp=1643723400, temperature=20.5, humidity=60, wind_speed=10.2, wind_direction=270)"
        self.assertEqual(repr(observation), expected_repr)

if __name__ == "__main__":
    unittest.main()
