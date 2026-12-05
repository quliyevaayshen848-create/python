
import streamlit as st
import pandas as pd
import json

from analyzer import analyze_feedback

st.set_page_config(
    page_title="Smart Feedback Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Smart Feedback Analyzer")
st.write("AI-powered Customer Feedback Analysis")

st.divider()

st.subheader("Analyze a single feedback")

feedback = st.text_area(
    "Enter customer feedback:",
    placeholder="Write your customer feedback here..."
)

if st.button("Analyze Feedback"):
    if feedback.strip():
        result = analyze_feedback(feedback)

        st.subheader("Analysis Result")

        st.write("**Sentiment:**", result["sentiment"])
        st.write("**Confidence:**", f'{result["confidence"]:.2%}')

        with open("feedback_results.json", "a", encoding="utf-8") as file:
            file.write(json.dumps(result, ensure_ascii=False) + "\n")

    else:
        st.warning("Please enter feedback first.")

st.divider()

st.subheader("Analyze CSV File")

uploaded_file = st.file_uploader(
    "Upload a CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    if "feedback" in df.columns:
        if st.button("Analyze CSV"):
            results = []

            for feedback_text in df["feedback"].dropna():
                result = analyze_feedback(str(feedback_text))
                results.append(result)

            results_df = pd.DataFrame(results)

            st.subheader("CSV Analysis Results")
            st.dataframe(results_df, use_container_width=True)

            with open("csv_results.json", "a", encoding="utf-8") as file:
                for result in results:
                    file.write(
                        json.dumps(result, ensure_ascii=False) + "\n"
                    )

            st.success("CSV analysis completed!")

    else:
        st.error("CSV file must contain a 'feedback' column.")
