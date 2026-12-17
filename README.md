<div align="center">

# 🎓 CourseCompass AI

### Discover your next course with content-based recommendations

**A futuristic learning-discovery dashboard built with Streamlit, TF-IDF and cosine similarity.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Status](https://img.shields.io/badge/Status-Local%20App%20Ready-16A34A?style=for-the-badge)

**[Features](#-features) · [How it works](#-how-it-works) · [Get started](#-getting-started) · [Limitations](#-limitations--responsible-interpretation)**

</div>

---

## ✨ Overview

**CourseCompass AI** is a content-based online course recommendation project (P727). Select a course and explore **up to five different course names** ranked using similarity between text-based course profiles. A modern, dark-themed Streamlit interface makes it easy to explore recommendations and course analytics.

> **What “AI” means here:** This project uses classical machine-learning/text-retrieval methods (TF-IDF and cosine similarity), **not** a generative AI model.

## 🚀 Features

| 🎯 Recommendations | 📊 Exploration | 🎨 Experience |
|---|---|---|
| Up to 5 distinct course names | Course rating, price and duration summaries | Futuristic dark dashboard |
| TF-IDF + cosine similarity ranking | Similarity scores | Interactive Streamlit interface |
| Difficulty and certification context | Course discovery and comparisons* | Downloadable recommendation results* |

*Some interface features depend on the `app.py` version being deployed. Check the running app for availability.*

## 🧠 How it works

```mermaid
flowchart LR
    A[Course dataset] --> B[Clean and prepare profiles]
    B --> C[Combine name, difficulty, certification]
    C --> D[TF-IDF vectorization]
    D --> E[Cosine similarity]
    F[Selected course] --> G[Find matching profile]
    E --> G
    G --> H[Rank similar profiles]
    H --> I[Remove repeated course names]
    I --> J[Show up to 5 recommendations]
    J --> K[Join aggregated course details]
```

1. **Prepare profiles:** Combine `course_name`, `difficulty_level`, and `certification_offered` into text features.
2. **Vectorize:** Use **TF-IDF** to convert those features into numerical representations.
3. **Compare:** Compute **cosine similarity** between course profiles.
4. **Recommend:** Rank matching profiles, exclude the selected course, and avoid repeating course names.
5. **Enrich:** Display aggregated course details alongside the suggestions.

## 📦 Dataset at a glance

| Attribute | Value |
|---|---:|
| Dataset | Online Course Recommendation Dataset V2 |
| Records | 100,000 |
| Columns | 14 |
| Unique course names | 20 |
| Distinct name/difficulty/certification profiles | 120 |

**Important:** Course IDs are not reliable unique identifiers of course offerings in this dataset. Recommendations are therefore deduplicated by **course name**. Ratings, prices and durations shown in the app are **aggregated by course name**; they should not be interpreted as verified details for a specific real-world course offering. The dataset does not establish a currency for `course_price`.

## 🛠️ Tech stack

| Layer | Tools |
|---|---|
| Application | Streamlit |
| Language | Python |
| Data processing | Pandas, NumPy |
| Text representation | Scikit-learn TF-IDF |
| Similarity ranking | Cosine similarity |
| Saved model artifacts | Joblib |
| Dataset input | Excel (`openpyxl`) |

## 📁 Project structure

```text
CourseCompass-AI/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── models/
    ├── course_profiles.pkl
    ├── course_details.pkl
    ├── similarity_matrix.pkl
    └── tfidf_vectorizer.pkl
```

> Notebooks and the original Excel dataset can be kept separately for experimentation. The Streamlit app reads the saved model artifacts from `models/`.

## ⚡ Getting started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/CourseCompass-AI.git
cd CourseCompass-AI
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Launch the app

```bash
python -m streamlit run app.py
```

Open the local URL printed in the terminal (typically `http://localhost:8501`).

> **Before running:** Ensure the four `.pkl` files listed above exist inside `models/`. Load Joblib/Pickle files **only from trusted sources**, as deserialization can execute code. For deployment, pin tested package versions to avoid model compatibility issues.

## ☁️ Deploy with Streamlit Community Cloud

1. Push `app.py`, `requirements.txt`, `README.md`, and the required `models/` files to GitHub.
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/).
3. Select your repository, `main` branch, and `app.py` entry point.
4. Deploy, then test course selection and recommendations on the live site.

**Deployment link:** _Add your live Streamlit URL here after deployment._

## 📐 Evaluation and interpretation

The project explored **TF-IDF + cosine similarity**, **CountVectorizer + cosine similarity**, **K-Means**, and **KNN**. The current deployment uses **TF-IDF + cosine similarity**.

- A **similarity score** measures text-based resemblance between profiles; it is **not accuracy**, user satisfaction, or a probability of course success.
- The current system does **not** learn individual user interests from past behavior, even though the original dataset includes behavioral fields.
- An evaluation using the same TF-IDF representation can favor TF-IDF-based methods. Independent relevance judgments or user feedback would be needed for stronger comparative claims.

## 🔭 Roadmap

- [x] Explore and clean the dataset
- [x] Compare candidate recommendation approaches
- [x] Build content-based recommendation logic
- [x] Create Streamlit interface
- [ ] Publish a verified live deployment link
- [ ] Add user preference and feedback signals
- [ ] Evaluate ranking quality with relevance labels
- [ ] Add course-level identifiers and verified provider links

## ⚠️ Limitations & responsible interpretation

This is an **educational recommendation prototype**. It does not guarantee that suggested courses are available, accredited, suitable for a particular learner, or priced as shown. Because there are only **20 unique course names**, the catalog is intentionally small. No claims of model accuracy or real-world recommendation effectiveness are made without independent ground-truth evaluation.

---

<div align="center">

### 🌌 Explore. Compare. Learn.

**CourseCompass AI · P727 · Data Science / Machine Learning Project**

Made with Python, Streamlit and curiosity.

</div>
