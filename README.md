# Fake News Detector using Machine Learning

A simple AI-based web application that detects whether a news article is **Fake News** or **Real News** using Machine Learning and Flask.

---

## 📌 Project Overview

Fake news spreads rapidly on social media and online platforms.
This project uses **Natural Language Processing (NLP)** and **Machine Learning** to classify news articles as:

* ✅ Real News
* ❌ Fake News

The application is built using:

* Python
* Flask
* Scikit-learn
* HTML
* CSS

---

## 🚀 Features

* User-friendly web interface
* Detects fake and real news instantly
* Machine Learning based prediction
* Attractive frontend with animations and transitions
* Uses TF-IDF vectorization for text processing

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Flask
* Joblib
* HTML
* CSS

---

## 📂 Project Structure

```text
fake_news_detector/
│
├── app.py
├── train_model.py
├── model.pkl
├── vectorizer.pkl
├── Fake.csv
├── True.csv
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

---

## 📊 Dataset

This project uses:

* `Fake.csv`
* `True.csv`

Dataset contains:

* title
* text
* subject
* date

Labels used:

* `0` → Fake News
* `1` → Real News

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone <your-github-repo-link>
```

### 2. Open Project Folder

```bash
cd fake_news_detector
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## ▶️ Train Model

Run:

```bash
python train_model.py
```

This generates:

* `model.pkl`
* `vectorizer.pkl`

---

## ▶️ Run Flask App

```bash
python app.py
```

Open browser:

```text
http://127.0.0.1:7000
```

---

## 🧠 Machine Learning Model

Model Used:

* Logistic Regression

Text Vectorization:

* TF-IDF Vectorizer

---

## 📸 Output

* Enter news text
* Click "Predict News"
* App displays:

  * Fake News
  * Real News

---

## ⚠️ Challenges Faced

* Module installation errors
* Wrong predictions due to label issues
* Flask routing and indentation errors
* Dataset handling issues

---

## ✅ Future Improvements

* Add deep learning models
* Improve prediction accuracy
* Add user authentication
* Deploy project online

---

## 👩‍💻 Author

Janhavi Kumavat

---
