import json
import os
import csv
from transformers import pipeline

print("Loading AI model. Please wait...")

classifier = pipeline(
    "text-classification",
    model="cardiffnlp/twitter-xlm-roberta-base-sentiment"
)

print("AI model loaded successfully!")


def analyze_feedback(feedback):
    if not feedback.strip():
        return {"error": "Feedback cannot be empty"}

    prediction = classifier(feedback.strip())[0]

    labels = {
        "negative": "Negative",
        "neutral": "Neutral",
        "positive": "Positive"
    }

    return {
        "feedback": feedback,
        "sentiment": labels[prediction["label"]],
        "confidence": round(prediction["score"], 4)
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

if __name__ == "__main__":
    analyze_csv()

    while True:
        feedback = input("\nEnter customer feedback (or 'exit' to quit): ")

        if feedback.lower() == "exit":
            print("Program closed.")
            break

        result = analyze_feedback(feedback)
        print(json.dumps(result, indent=4))

        with open("feedback_results.json", "a", encoding="utf-8") as file:
            file.write(json.dumps(result, ensure_ascii=False) + "\n")