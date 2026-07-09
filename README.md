# AI Review Sentiment Chatbot

An AI-powered sentiment analysis application built with **Python**, **Streamlit**, and **Hugging Face Transformers**. The application analyzes user reviews in real time and classifies them as **Positive** or **Negative** using a pre-trained RoBERTa sentiment analysis model.

---

##  Project Overview

The AI Review Sentiment Chatbot is a Natural Language Processing (NLP) application that allows users to enter a product or service review and instantly receive sentiment analysis results.

The application uses the **cardiffnlp/twitter-roberta-base-sentiment-latest** model hosted on Hugging Face Inference API to predict whether the review expresses positive or negative sentiment. It also displays the confidence score and provides a simple interpretation of the result.

This project demonstrates how pre-trained transformer models can be integrated into web applications using Streamlit.

---

## Features

- Real-time sentiment analysis
- User-friendly Streamlit interface
- AI-powered review classification
- Confidence score for predictions
- Positive and negative sentiment detection
- Uses Hugging Face Inference API
- Secure API key management using `.env`

---

## Technologies Used

- Python
- Streamlit
- Hugging Face Inference API
- Transformers
- RoBERTa
- python-dotenv
- Natural Language Processing (NLP)

---

##  How the System Works

The application follows these steps:

1. User enters a review.
2. Streamlit sends the review to the Hugging Face API.
3. The RoBERTa model processes the text.
4. The model predicts the sentiment.
5. The confidence score is calculated.
6. The application displays:
   - Sentiment label
   - Confidence score
   - Sentiment interpretation

---

##  Project Structure

```
project/
│
├── app.py
├── .env
├── requirements.txt
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/your-username/your-repository.git
cd your-repository
```

### Create a virtual environment (Optional)

```bash
python -m venv venv
```

### Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

or install manually

```bash
pip install streamlit huggingface_hub python-dotenv
```

---

##  Environment Variables

Create a `.env` file in the project folder.

```
HF_TOKEN=your_huggingface_api_token
```

---

##  Running the Application

Start the Streamlit app:

```bash
streamlit run app.py
```

The application will automatically open in your web browser.

---

##  AI Model

Model Used:

**cardiffnlp/twitter-roberta-base-sentiment-latest**

This transformer model is trained for sentiment analysis and classifies text into positive or negative sentiment with confidence scores.

---

##  Code Workflow

### Load Environment Variables

```python
load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")
```

### Create Hugging Face Client

```python
client = InferenceClient(
    provider="hf-inference",
    api_key=HF_TOKEN
)
```

### Analyze Review

```python
result = client.text_classification(
    review,
    model="cardiffnlp/twitter-roberta-base-sentiment-latest"
)
```

### Display Result

The application displays:

- Sentiment
- Confidence Score
- Interpretation Message

---

## Example Output

**Input Review**

```
The product quality is excellent and delivery was very fast.
```

**Output**

```
Sentiment: POSITIVE 😊

Confidence: 99.31%

Users generally had a good experience.
```

---

##  Applications

- Product Review Analysis
- Customer Feedback Monitoring
- Brand Reputation Analysis
- Social Media Sentiment Analysis
- E-commerce Platforms
- Business Intelligence
- Market Research
- Customer Support Systems

---

##  Future Improvements

- Support Neutral sentiment
- Display sentiment charts
- Store review history
- Batch review analysis
- Export results to CSV
- Multi-language sentiment analysis
- Dashboard with analytics
- Deploy using Streamlit Cloud

---

##  Learning Outcomes

This project demonstrates:

- Natural Language Processing (NLP)
- Sentiment Analysis
- Hugging Face Inference API
- Transformer Models
- Streamlit Web Applications
- API Integration
- Environment Variable Management

---

##  License

This project is licensed under the MIT License.

---

##  Author

Developed using Python, Streamlit, and Hugging Face Transformers as a real-time AI sentiment analysis application.
