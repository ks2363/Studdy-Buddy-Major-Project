# core/learner_model.py
"""
Maintains a lightweight learner profile.
Acts as the 'state' for adaptive learning.
"""

class LearnerProfile:
    def __init__(self):
        # Initial assumptions (cold start)
        self.level = "beginner"     # beginner | intermediate | advanced
        self.preferred_style = "conceptual"  # conceptual | exam-oriented | example-driven
        self.performance_score = 0.5  # 0 to 1 (updated over time)
        self.interactions = 0

    def update_after_interaction(self, success: bool):
        """
        Update learner model after an interaction.
        """
        self.interactions += 1

        if success:
            self.performance_score = min(1.0, self.performance_score + 0.05)
        else:
            self.performance_score = max(0.0, self.performance_score - 0.05)

        # Update level based on performance
        if self.performance_score < 0.4:
            self.level = "beginner"
        elif self.performance_score < 0.7:
            self.level = "intermediate"
        else:
            self.level = "advanced"

    def as_context(self) -> dict:
        """
        Export profile as context for decision-making.
        """
        return {
            "level": self.level,
            "style": self.preferred_style,
            "score": self.performance_score,
            "interactions": self.interactions
        }
