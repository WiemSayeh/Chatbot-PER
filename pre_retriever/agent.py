class Agent:
    def __init__(self, name="Psychiatre"):
        self.name = name
        self.role = "psychiatre"
        self.behavior_style = "empathique"

    def set_behavior_style(self, style: str):
        self.behavior_style = style

    def get_summary(self):
        return {
            "name": self.name,
            "role": self.role,
            "behavior_style": self.behavior_style
        }
