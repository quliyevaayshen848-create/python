
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from analyzer import analyze_feedback

# Test faylını oxuyuruq
df = pd.read_csv("test_data.csv")

true_labels = []
predicted_labels = []

print("\nModel testing started...\n")

# Hər rəyi analiz edirik
for _, row in df.iterrows():

    feedback = row["feedback"]
    true_sentiment = row["true_sentiment"]

    result = analyze_feedback(feedback)

    predicted_sentiment = result["sentiment"]

    true_labels.append(true_sentiment)
    predicted_labels.append(predicted_sentiment)

    print("Feedback:", feedback)
    print("Correct:", true_sentiment)
    print("Predicted:", predicted_sentiment)
    print("-" * 50)

# Qiymətləndirmə
accuracy = accuracy_score(true_labels, predicted_labels)

precision = precision_score(
    true_labels,
    predicted_labels,
    average="macro",
    zero_division=0
)

recall = recall_score(
    true_labels,
    predicted_labels,
    average="macro",
    zero_division=0
)

f1 = f1_score(
    true_labels,
    predicted_labels,
    average="macro",
    zero_division=0
)

print("\n===== MODEL EVALUATION =====")

print(f"Accuracy:  {accuracy:.2%}")
print(f"Precision: {precision:.2%}")
print(f"Recall:    {recall:.2%}")
print(f"F1-score:  {f1:.2%}")

print("\n===== CLASSIFICATION REPORT =====")

print(
    classification_report(
        true_labels,
        predicted_labels,
        labels=["Positive", "Neutral", "Negative"],
        zero_division=0
    )
)

print("\n===== CONFUSION MATRIX =====")

print(
    confusion_matrix(
        true_labels,
        predicted_labels,
        labels=["Positive", "Neutral", "Negative"]
    )
)

# Səhv nəticələri göstəririk
print("\n===== INCORRECT PREDICTIONS =====")

for i in range(len(true_labels)):
    if true_labels[i] != predicted_labels[i]:
        print("Feedback:", df.iloc[i]["feedback"])
        print("Expected:", true_labels[i])
        print("Predicted:", predicted_labels[i])
        print("-" * 50)
