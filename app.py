
import streamlit as st
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# -------------------------------
# 1. Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 Movie Recommendation System")
st.write("Find movies similar to your favourite movie!")


# -------------------------------
# 2. Load Dataset
# -------------------------------

df=pd.read_csv("movies.csv")


# -------------------------------
# 3. TF-IDF Vectorization
# -------------------------------

tfidf=TfidfVectorizer(max_features=500,ngram_range=(1,2))

tfidf_matrix=tfidf.fit_transform(df["tags"])


# -------------------------------
# 4. Cosine Similarity
# -------------------------------

similarity=cosine_similarity(tfidf_matrix)


# -------------------------------
# 5. Recommendation Function
# -------------------------------

def recommend(item_name, top_n=5):
    index = df[df['title'] == item_name].index[0]
    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    scores = scores[1:top_n+1]
    recommendations = []

    for i, score in scores:
        recommendations.append(df.iloc[i]['title'])
    return recommendations


# -------------------------------
# 6. Streamlit User Interface
# -------------------------------

st.subheader("Select Your Favourite Movie")

selected_movie = st.selectbox(
    "Choose a movie:",
    df['title'].tolist()
)

top_n = st.slider(
    "Number of recommendations:",
    min_value=1,
    max_value=min(10, len(df)-1),
    value=min(5, len(df)-1)
)


# -------------------------------
# 7. Recommend Button
# -------------------------------

if st.button("Recommend Movies"):

    result = recommend(selected_movie, top_n)

    st.subheader("Recommended Movies")

    for i, movie in enumerate(result, start=1):
        st.write(f"{i}. 🎬 {movie}")


