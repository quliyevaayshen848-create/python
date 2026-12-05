## 🌐 Live Demo

Try Luna AI online:

[Open Luna AI Application](https://python-rnrehfsy7a3kv7xvsojsaj.streamlit.app/)

# 🌙 Luna AI — Smart Feedback Analyzer

**Luna AI** is an AI-powered customer feedback analysis application designed to help businesses understand customer opinions, identify common problems, and evaluate customer satisfaction.

The application analyzes individual customer feedback and CSV files using a pretrained multilingual sentiment analysis model.

## ✨ Features

- **Sentiment Analysis:** Classifies customer feedback as Positive, Neutral, or Negative.
- **Topic Detection:** Identifies topics such as Price, Service, Quality, and Delivery.
- **Sarcasm Warning:** Detects possible sarcastic expressions using a rule-based approach.
- **CSV Analysis:** Processes multiple customer feedback entries from CSV files.
- **Dashboard:** Displays sentiment statistics, topic distributions, and analysis results.
- **JSON and CSV Export:** Allows users to download analysis results.
- **Multilingual Interface:** Supports Azerbaijani, English, and Russian.
- **Light and Dark Themes:** Provides customizable interface themes.

## 🛠️ Technologies

- Python
- Streamlit
- Hugging Face Transformers
- CardiffNLP XLM-RoBERTa Sentiment Model
- Pandas
- Scikit-learn

## 🤖 AI Model

The project uses the pretrained model:

`cardiffnlp/twitter-xlm-roberta-base-sentiment`

The model was selected because it supports multilingual sentiment analysis and can classify text into positive, neutral, and negative sentiment categories.

Topic detection is implemented using keyword-based rules. Possible sarcasm is identified through a separate rule-based heuristic.

## 📊 Model Evaluation

The model was evaluated using a manually labeled dataset containing 18 feedback examples.

| Metric | Result |
|---|---:|
| Accuracy | 83.33% |
| Macro Precision | 85.71% |
| Macro Recall | 83.33% |
| Macro F1-score | 83.08% |

**Note:** These results are preliminary because the evaluation dataset is small. They should not be interpreted as a general measure of model performance.

## 📁 Project Structure

```text
Smart-Feedback-Analyzer/
│
├── analyzer.py
├── app.py
├── evaluate_model.py
├── test_data.csv
├── feedback.csv
├── feedback_results.json
├── csv_results.json
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/quliyevaayshen848-create/python.git
```

### 2. Open the project directory

```bash
cd python/Smart-Feedback-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧪 Model Evaluation

To evaluate the sentiment analysis model, run:

```bash
python evaluate_model.py
```

The evaluation script calculates accuracy, precision, recall, and F1-score using Scikit-learn.

## 💡 Technical Decisions

- A pretrained multilingual model was selected to avoid training a sentiment model from scratch.
- Keyword-based topic detection was implemented to identify common customer complaint categories.
- A rule-based sarcasm warning was added as an additional feature. It is a heuristic and does not guarantee accurate sarcasm detection.
- CSV processing was included to support analysis of multiple customer reviews.
- Streamlit was selected to build an interactive web interface with minimal setup.

## 🚀 Future Improvements

- Expand the evaluation dataset.
- Improve topic detection using machine learning.
- Develop a more advanced sarcasm detection component.
- Add more languages and customer feedback categories.
- Improve model performance through additional evaluation and testing.

## 👩‍💻 Author

**Ayşən Quliyeva**

GitHub: [quliyevaayshen848-create](https://github.com/quliyevaayshen848-create)

---

*Luna AI — Turning customer feedback into meaningful insights.* 🌙