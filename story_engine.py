class TrendEngine:

    CATEGORIES = [
        "Comedy",
        "Entertainment",
        "Suspense",
        "Mystery",
        "Science Storytelling"
    ]

    def create_research_plan(self, category):

        if category not in self.CATEGORIES:
            category = "Entertainment"

        queries = [
            f"{category} Hindi Shorts",
            f"Trending {category} videos",
            f"Viral Hindi {category} stories",
            f"Original {category} video ideas"
        ]

        return {
            "channel": "GB BAWAL",
            "category": category,
            "status": "Research Plan Ready",
            "research_queries": queries,
            "analysis_points": [
                "Strong Opening Hook",
                "Audience Curiosity",
                "Comedy and Emotion",
                "Story Format",
                "Original Video Opportunity"
            ],
            "rules": [
                "Never copy another creator",
                "Create original characters",
                "Use Hindi dialogues",
                "Build a surprising ending"
            ]
        }
