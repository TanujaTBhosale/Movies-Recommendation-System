import streamlit as st
import pickle
import joblib

st.title("Movie Recommendation System")

with open("movies.pickle","rb") as m:
    movies=pickle.load(m)

similarity=joblib.load('similarity.joblib','rb')

title=movies["title"].values

def recommend(movie_name):
    movie_index=movies[movies["title"]==movie_name].index[0]
    recommendations=similarity[movie_index]
    top5=sorted(enumerate(recommendations),reverse=True,key=lambda x: x[1])[1:6]
    result=[]
    for i in top5:
        result.append(movies.iloc[i[0]].title)
    return result



movie_name=st.selectbox("Enter the Movie Name",title)

if st.button("Recommend"):
    st.subheader("Recommended Movies")
    recommendations=recommend(movie_name)
    for i in recommendations:
        st.write(f"{i}")
    