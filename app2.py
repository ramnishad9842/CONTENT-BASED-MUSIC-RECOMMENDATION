import streamlit as st
import pickle
import pandas as pd

# Load pickle file
with open("rec_music.pkl", "rb") as f:
    data = pickle.load(f)

new_df = data["new_df"]
similarity = data["similarity"]

# Recommendation function
def recommend(song):
    if song not in new_df['title'].values:
        return ["❌ Song not found in dataset"]

    # Find song index
    index = new_df[new_df['title'] == song].index[0]

    # Get similarity scores
    distances = list(enumerate(similarity[index]))

    # Sort by similarity (highest first, skip the first one since it's the same song)
    songs = sorted(distances, key=lambda x: x[1], reverse=True)[1:6]

    recommended_songs = [new_df.iloc[i[0]].title for i in songs]
    return recommended_songs


# ---------------- Streamlit UI ----------------
st.title("🎵 Music Recommendation System")

# Dropdown with all song titles
song_name = st.selectbox("Choose a song title:", new_df['title'].values)

if st.button("Recommend"):
    recommendations = recommend(song_name)
    st.write("### Recommended Songs:")
    for i, rec in enumerate(recommendations, start=1):
        st.write(f"{i}. {rec}")
