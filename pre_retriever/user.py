class Patient:
    def __init__(self, user_id):
        self.user_id = user_id
        self.gender = None
        self.birth_date = None
        self.condition = None
        self.preferences = {}
        self.history = []

    def set_basic_info(self, gender, birth_date, condition):
        self.gender = gender
        self.birth_date = birth_date
        self.condition = condition

    def set_preferences(self, preferences: dict):
        self.preferences.update(preferences)

    def add_interaction(self, message: str):
        self.history.append(message)

    def get_summary(self):
        return {
            "user_id": self.user_id,
            "gender": self.gender,
            "birth_date": self.birth_date,
            "condition": self.condition,
            "preferences": self.preferences,
            "history": self.history
        }
