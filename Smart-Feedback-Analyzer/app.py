
import streamlit as st
import pandas as pd
import json

from analyzer import analyze_feedback

st.set_page_config(
    page_title="Smart Feedback Analyzer",
    page_icon="📊",
    layout="wide"
)

# Session state
if "results" not in st.session_state:
    st.session_state.results = []

if "csv_results" not in st.session_state:
    st.session_state.csv_results = []

# Header
st.title("📊 Smart Feedback Analyzer")
st.caption("AI-powered Customer Feedback Analysis")
st.divider()

# Single feedback analysis
st.header("💬 Single Feedback Analysis")

feedback = st.text_area(
    "Enter customer feedback:",
    placeholder="Write your customer feedback here..."
)

if st.button("Analyze Feedback"):
    if feedback.strip():
        result = analyze_feedback(feedback)

        if "error" not in result:
            st.session_state.results.append(result)
            st.success("Feedback analyzed successfully!")
        else:
            st.warning(result["error"])
    else:
        st.warning("Please enter feedback first.")

# CSV analysis
st.divider()
st.header("📁 CSV File Analysis")

uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

        if "feedback" not in df.columns:
            st.error("CSV file must contain a 'feedback' column.")

        elif st.button("Analyze CSV"):
            results = []

            for text in df["feedback"].dropna():
                result = analyze_feedback(str(text))

                if "error" not in result:
                    results.append(result)

            st.session_state.csv_results = results
            st.session_state.results.extend(results)

            st.success("CSV analysis completed!")

    except Exception as e:
        st.error(f"Error reading CSV: {e}")

# Dashboard
st.divider()
st.header("📈 Analytics Dashboard")

all_results = st.session_state.results

if all_results:
    results_df = pd.DataFrame(all_results)

    total = len(results_df)
    sentiment_counts = (
        results_df["sentiment"]
        .value_counts()
        .reindex(["Positive", "Neutral", "Negative"], fill_value=0)
    )

    positive = int(sentiment_counts["Positive"])
    neutral = int(sentiment_counts["Neutral"])
    negative = int(sentiment_counts["Negative"])

    # Metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Feedback", total)
    col2.metric("Positive", positive)
    col3.metric("Neutral", neutral)
    col4.metric("Negative", negative)

    # Chart
    st.subheader("Sentiment Distribution")
    chart_df = pd.DataFrame({
        "Sentiment": sentiment_counts.index,
        "Count": sentiment_counts.values
    })

    st.bar_chart(
        chart_df.set_index("Sentiment")
    )

    # Results table
    st.subheader("Analysis Results")
    st.dataframe(results_df, use_container_width=True)

    # Downloads
    st.subheader("Download Results")

    csv_data = results_df.to_csv(index=False).encode("utf-8-sig")
    json_data = json.dumps(
        all_results,
        ensure_ascii=False,
        indent=4
    ).encode("utf-8")

    col1, col2 = st.columns(2)

    col1.download_button(
        "⬇️ Download CSV",
        data=csv_data,
        file_name="feedback_analysis.csv",
        mime="text/csv"
    )

    col2.download_button(
        "⬇️ Download JSON",
        data=json_data,
        file_name="feedback_analysis.json",
        mime="application/json"
    )

else:
    st.info("Analyze feedback or upload a CSV file to see dashboard statistics.")
