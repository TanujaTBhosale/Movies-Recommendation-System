
# 🎬 Movie Recommendation System

A content-based Movie Recommendation System developed using Python, Machine Learning and Streamlit.

The application recommends movies similar to a user's favourite movie using TF-IDF Vectorization and Cosine Similarity.

## 🚀 Project Overview

This project uses movie tags to identify similarities between movies and recommend the most relevant movies.

Users can:
- Select their favourite movie.
- Choose the number of recommendations.
- Get similar movie recommendations instantly.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- TF-IDF Vectorization
- Cosine Similarity

## 🧠 Machine Learning Concepts

### 1. TF-IDF Vectorization

TF-IDF (Term Frequency-Inverse Document Frequency) converts movie tags into numerical vectors based on the importance of words.

### 2. Cosine Similarity

Cosine Similarity measures the similarity between movie vectors.

Movies with higher similarity scores are considered more relevant and are recommended to the user.

## 📂 Project Structure

    Movie-Recommendation-System/
    │
    ├── app.py
    ├── movies.csv
    ├── requirements.txt
    └── README.md

## ⚙️ Installation and Setup

### Step 1: Clone the repository

    git clone YOUR_GITHUB_REPOSITORY_URL

### Step 2: Navigate to the project folder

    cd Movie-Recommendation-System

### Step 3: Create a Conda environment (optional)

    conda create -n movie_env python=3.11

### Step 4: Activate the environment

    conda activate movie_env

### Step 5: Install dependencies

    pip install -r requirements.txt

### Step 6: Run the Streamlit application

    streamlit run app.py

## 💻 Application Features

- Simple and interactive Streamlit interface.
- Movie selection using a dropdown menu.
- Adjustable number of recommendations.
- Content-based filtering approach.

## 📌 Recommendation Method

1. Load the movie dataset.
2. Apply TF-IDF Vectorization to movie tags.
3. Calculate Cosine Similarity between movies.
4. Identify the most similar movies.
5. Display the top recommendations.

## 👩‍💻 Author

Developed as a Machine Learning project using Python and Streamlit.
