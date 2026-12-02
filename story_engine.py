class StoryEngine:

    def create_story_brief(self, topic, genre="Comedy"):

        prompt = f"""
तुम GB BAWAL के Professional Hindi
Comedy Story Writer हो।

विषय: {topic}
Genre: {genre}

एक Original कहानी बनाओ।

नियम:
1. पहले 2 सेकंड में दमदार Hook।
2. Curiosity Loop।
3. कुल 5 Scenes।
4. वीडियो 30-35 सेकंड का।
5. हर Scene में Hindi Dialogue।
6. मजेदार Expressions और Comedy।
7. हर Scene के लिए 9:16 Visual Prompt।
8. अंत में मजेदार Twist।
9. Ending शुरुआत से जुड़ी हो।
10. कहानी कॉपी नहीं होनी चाहिए।

हर Scene में:
- Visual
- Character Action
- Hindi Dialogue
- Camera Movement
- Sound Effects
- Duration

सभी जवाब आसान हिंदी में दो।
"""

        return {
            "channel": "GB BAWAL",
            "topic": topic,
            "genre": genre,
            "status": "AI Prompt Ready",
            "ai_prompt": prompt
        }
