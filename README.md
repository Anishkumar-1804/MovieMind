🎬 MovieMind

MovieMind is a content-based movie recommendation system built with **Streamlit**. It helps users discover similar movies based on genres, cast, director, keywords, and plot using machine learning techniques, delivering fast and personalized recommendations through an intuitive web interface.

## 🚀 Features

* 🎥 Search and select any movie
* 🤖 Personalized content-based recommendations
* ⚡ Instant recommendations with pre-computed similarity
* 🔍 Similarity score-based ranking
* 📊 Clean and interactive Streamlit dashboard
* 🎬 Supports a dataset of over 10,000 movies

## 🧠 Recommendation Model

* **Algorithm:** Content-Based Filtering
* **Vectorization:** TF-IDF (Term Frequency–Inverse Document Frequency)
* **Similarity Metric:** Cosine Similarity

### How It Works

* Movie metadata including **genres, director, cast, keywords, and overview** is combined into a single text representation.
* **TF-IDF Vectorization** converts this information into numerical feature vectors while emphasizing distinctive terms.
* **Cosine Similarity** measures the similarity between movie vectors and recommends the most relevant titles.
* Pre-computed similarity matrices are cached in memory to deliver **real-time recommendations** across more than **10,000 movies**.

## 🛠️ Tech Stack

* Python
* Streamlit
* Scikit-learn
* Pandas
* NumPy

## ▶️ Installation

```bash
git clone https://github.com/your-username/MovieMind.git
cd MovieMind
pip install -r requirements.txt
streamlit run app.py
```

## 🎯 Use Cases

* Personalized Movie Recommendations
* Content Discovery
* Entertainment Platforms
* Recommendation System Learning
* Machine Learning Portfolio Projects

## 👨‍💻 Author

Developed as part of a Machine Learning internship to demonstrate a practical content-based recommendation system using TF-IDF vectorization and Cosine Similarity.
