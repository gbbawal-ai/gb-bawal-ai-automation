
from datetime import datetime, timezone

class TrendEngine:

    CATEGORIES = [
        "Comedy",
        "Entertainment",
        "Suspense",
        "Mystery",
        "Science Storytelling"
    ]

    STORY_RULES = [
        "Open a Curiosity Loop",
        "Tell One Story",
        "Add Real Tension",
        "Make It Visual",
        "Lead With Emotion",
        "Add a Ticking Clock",
        "Echo the Beginning at the End"
    ]

    def create_research_plan(self, category):

        if category not in self.CATEGORIES:
            category = "Entertainment"

        return {
            "project": "GB BAWAL AI",
            "category": category,
            "research_status": "Plan Created",
            "research_date": datetime.now(
                timezone.utc
            ).isoformat(),
            "analysis": [
                "Trending Topics",
                "Popular Video Hooks",
                "Audience Interest",
                "Competitor Story Formats",
                "Original Story Opportunities"
            ],
            "story_rules": self.STORY_RULES
        }


if __name__ == "__main__":
    engine = TrendEngine()
    print(engine.create_research_plan("Comedy"))
  
