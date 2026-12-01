
class StoryEngine:

    RULES = [
        "Open a Curiosity Loop",
        "Tell One Story",
        "Add Real Tension",
        "Make It Visual",
        "Lead With Emotion",
        "Add a Ticking Clock",
        "Echo the Beginning at the End"
    ]

    GENRES = [
        "Comedy",
        "Entertainment",
        "Suspense",
        "Mystery",
        "Science Storytelling"
    ]

    def create_story_brief(self, topic, genre="Comedy"):

        if genre not in self.GENRES:
            genre = "Comedy"

        return {
            "topic": topic,
            "genre": genre,
            "language": "Hindi",
            "originality": "Create an original story",
            "storytelling_rules": self.RULES,
            "scenes": 5,
            "hook": "Start with a surprising event",
            "ending": "Connect the ending to the opening"
        }


if __name__ == "__main__":
    engine = StoryEngine()

    result = engine.create_story_brief(
        "एक रहस्यमयी मशीन",
        "Suspense"
    )

    print(result)
  
