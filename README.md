# python# Smart Feedback Analyzer

An AI-powered tool that analyzes customer feedback and classifies its sentiment as Positive, Negative, or Neutral.

## Project Overview

Smart Feedback Analyzer uses a pre-trained NLP model to understand customer feedback and identify its sentiment. It also provides a confidence score for each prediction.

## Technologies Used

- Python
- Hugging Face Transformers
- PyTorch
- CardiffNLP XLM-RoBERTa Sentiment Model

## AI Model

`cardiffnlp/twitter-xlm-roberta-base-sentiment`

## Features

- Customer feedback analysis
- Positive, Negative, and Neutral classification
- Confidence score calculation
- Empty input validation
- JSON-formatted results

## Installation

Install the required library:

```bash
pip install transformers torch
```

## Run the Project

```bash
python analyzer.py
```

Enter customer feedback when prompted. Type `exit` to close the program.

## Example Output

```json
{
    "feedback": "The product is amazing. I really like it.",
    "sentiment": "Positive",
    "confidence": 0.9434
}
```

## Project Status

Beginner AI Engineering Project – In Development

## Author

Ayshen Guliyevas