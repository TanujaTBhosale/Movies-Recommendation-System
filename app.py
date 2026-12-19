
import streamlit as st
import pandas as pd
import joblib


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

@st.cache_data
def load_data():
    df = pd.read_csv("movies.csv")
    return df

df = load_data()


# -------------------------------
# 3. Load Cosine Similarity Matrix
# -------------------------------

@st.cache_resource
def load_similarity():
    similarity = joblib.load("cosine_similarity.pkl")
    return similarity

cosine_sim = load_similarity()

# -------------------------------
# 4. Recommendation Function
# -------------------------------

def recommend(item_name, top_n=5):
    index = df[df['title'] == item_name].index[0]
    scores = list(enumerate(cosine_sim[index]))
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


