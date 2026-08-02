class PriorityEngine:
    def __init__(self):
        self.urgent_words = [
            "urgent",
            "asap",
            "emergency",
            "deadline",
            "meeting",
            "interview",
            "payment",
            "security",
            "otp",
            "verification",
            "bank"
        ]

        self.spam_words = [
            "lottery",
            "winner",
            "free money",
            "casino",
            "crypto",
            "claim prize",
            "offer"
        ]

    def predict(self, message):
        text = message.lower()

        # Spam Detection
        for word in self.spam_words:
            if word in text:
                return {
                    "priority": "Spam",
                    "score": 0.98,
                    "color": "Red"
                }

        # Urgent Detection
        for word in self.urgent_words:
            if word in text:
                return {
                    "priority": "High",
                    "score": 0.95,
                    "color": "Orange"
                }

        # Normal Message
        return {
            "priority": "Normal",
            "score": 0.70,
            "color": "Green"
        }