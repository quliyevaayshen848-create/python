
import json
import csv
from transformers import pipeline

print("Loading AI model. Please wait...")

classifier = pipeline(
    "text-classification",
    model="cardiffnlp/twitter-xlm-roberta-base-sentiment"
)

print("AI model loaded successfully!")


# Topic keywords
TOPIC_KEYWORDS = {
    "Qiymət": [
        "qiymət", "baha", "ucuz", "endirim",
        "price", "expensive", "cheap", "discount", "cost"
    ],

    "Xidmət": [
        "xidmət", "personal", "əməkdaş",
        "müştəri xidməti", "dəstək", "münasibət",
        "service", "staff", "support", "employee"
    ],

    "Keyfiyyət": [
        "keyfiyyət", "keyfiyyətli", "keyfiyyətsiz",
    "xarab", "qüsur", "defekt",
    "quality", "broken", "defective"
    ],

    "Çatdırılma": [
        "çatdırılma", "çatdırılma gecik",
        "gecik", "sifariş", "kuryer", "göndəriş",
        "delivery", "late", "shipping", "order", "courier"
    ]
}


def detect_topics(feedback):
    text = feedback.lower()

    detected_topics = []

    for topic, keywords in TOPIC_KEYWORDS.items():
        if any(keyword in text for keyword in keywords):
            detected_topics.append(topic)

    return detected_topics if detected_topics else ["Digər"]

# Possible sarcasm detection

SARCASM_INDICATORS = [
    "əla,",
    "möhtəşəm,",
    "super,",
    "çox gözəl,",
    "great,",
    "wonderful,",
    "amazing,",
    "fantastic,"
]

NEGATIVE_CONTEXT = [
    "gecik",
    "gec gəldi",
    "10 günə",
    "iki həftə",
    "gec çatdır",
    "late",
    "delayed",
    "days to arrive"
]


def detect_possible_sarcasm(feedback):
    text = feedback.lower()

    has_positive_expression = any(
        phrase in text
        for phrase in SARCASM_INDICATORS
    )

    has_negative_context = any(
        phrase in text
        for phrase in NEGATIVE_CONTEXT
    )

    return has_positive_expression and has_negative_context


def analyze_feedback(feedback):
    if not feedback or not feedback.strip():
        return {"error": "Feedback cannot be empty"}

    prediction = classifier(feedback.strip())[0]

    labels = {
        "negative": "Negative",
        "neutral": "Neutral",
        "positive": "Positive"
    }

    topics = detect_topics(feedback)
    possible_sarcasm = detect_possible_sarcasm(feedback)
    return {
        "feedback": feedback,
        "sentiment": labels[prediction["label"].lower()],
        "confidence": round(prediction["score"], 4),
        "topics": topics,
        "possible_sarcasm": possible_sarcasm
    }


def analyze_csv():
    with open("feedback.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        with open("csv_results.json", "a", encoding="utf-8") as output:
            for row in reader:
                feedback = row["feedback"]
                result = analyze_feedback(feedback)

                print(json.dumps(result, indent=4, ensure_ascii=False))

                output.write(
                    json.dumps(result, ensure_ascii=False) + "\n"
                )
