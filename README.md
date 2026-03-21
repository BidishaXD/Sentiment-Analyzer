# Text-Based Sentiment Analyzer

A lightweight, real-time web application built with **Python** and **Streamlit** that classifies the emotional tone of text as Positive, Negative, or Neutral. This project uses the NLTK VADER model for high-accuracy natural language processing without requiring a database.

---

## ✨ Features
- **Instant Analysis:** Classifies text sentiment in milliseconds.
- **Detailed Metrics:** Provides raw scores for Positivity, Neutrality, and Negativity.
- **Text Preprocessing:** Automated cleaning of URLs and extra whitespace via a modular `utils.py` system.
- **Visual Feedback:** Color-coded results and interactive "Polarity Meter."
- **Export Data:** Download your analysis results as a `.txt` report.

---

## 🛠️ Tech Stack
- **Language:** Python 3.10+
- **Frontend/UI:** [Streamlit](https://streamlit.io/)
- **NLP Engine:** [NLTK (VADER)](https://www.nltk.org/)
- **Deployment:** Streamlit Community Cloud

---

## 📂 Project Structure
```text
sentiment-analyzer/
├── app.py              # Main Streamlit application (UI & logic)
├── utils.py            # Helper functions (Text cleaning & formatting)
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/BidishaXD/Sentiment-Analyzer.git
cd Sentiment-Analyzer
```

### 2. Create a Virtual Environment (Recommended)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
streamlit run app.py
```

---

## 🧪 How It Works
The app follows a modular architecture:
1. **Input:** User enters text into the Streamlit interface.
2. **Preprocessing:** `utils.py` cleans the text (lowercase, URL removal).
3. **Analysis:** The `VADER` lexicon calculates a "Compound Score" between -1 and 1.
4. **Output:** The UI displays a sentiment label and offers a downloadable summary.

---

## 📝 License
Distributed under the MIT License. See `LICENSE` for more information.

---

**Developed by [Bidisha Dutta]** 
