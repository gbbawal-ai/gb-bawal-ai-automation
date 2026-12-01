
class SEOEngine:

    def generate_seo(self, topic, genre="Comedy"):

        return {
            "channel": "GB BAWAL",
            "topic": topic,
            "genre": genre,
            "title_ideas": [
                f"{topic} का ऐसा राज़ जो किसी ने नहीं सोचा!",
                f"{topic} के साथ आखिर हुआ क्या?",
                f"{topic} देखकर आप भी हैरान रह जाएंगे!"
            ],
            "description": (
                f"देखिए GB BAWAL की नई "
                f"{genre} कहानी: {topic}\n"
                "ऐसी ही मनोरंजक कहानियों के लिए "
                "चैनल को Subscribe करें।"
            ),
            "hashtags": [
                "#GBBAWAL",
                "#HindiComedy",
                "#Entertainment",
                "#Suspense",
                "#HindiStory"
            ],
            "thumbnail_text": [
                "आखिर हुआ क्या?",
                "ये कैसे हुआ?",
                "चौंकाने वाला राज़!"
            ]
        }


if __name__ == "__main__":
    engine = SEOEngine()
    print(engine.generate_seo(
        "रहस्यमयी मशीन",
        "Suspense"
    ))
  
