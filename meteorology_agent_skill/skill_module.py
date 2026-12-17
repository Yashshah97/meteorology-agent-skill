"""
Self-describing skill module for LLM agent discovery.

This module defines a skill that can be discovered by an LLM agent.
The skill's capabilities and metadata are described in the `skill` function.
"""

class SkillModule:
    def __init__(self):
        self.name = "Meteorology Agent Skill"
        self.description = "A skill for weather station observations"

    def skill(self):
        """
        Returns a dictionary describing this skill.

        :return: A dictionary with the following keys:
            - name (str): The name of this skill.
            - description (str): A brief description of this skill.
            - capabilities (list[str]): A list of capabilities provided by this skill.
        """
        return {
            "name": self.name,
            "description": self.description,
            "capabilities": ["weather_forecast", "current_conditions"]
        }

def get_skill_module():
    """
    Returns an instance of the SkillModule class.

    :return: An instance of the SkillModule class.
    """
    return SkillModule()

# Example usage:
if __name__ == "__main__":
    skill = get_skill_module()
    print(skill.skill())
