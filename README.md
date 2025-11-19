🎵 Spotify Music Data Analysis

A data exploration project analyzing 230k+ Spotify tracks to uncover global music trends using Python, Plotly, and Streamlit.

📌 Overview

This project explores Spotify music data to identify:

Most popular genres

Top artists and tracks

How audio features (energy, danceability, acousticness, loudness, etc.) influence popularity

Genre-level audio signatures and listener trends

A Streamlit dashboard provides an interactive way to explore all insights.

📂 Dataset

Source: SpotifyFeatures.xlsx
After preprocessing → spotify_processed.csv

Key columns:
genre, artist_name, track_name, popularity, danceability, energy, acousticness, loudness, tempo, valence, mode, key, speechiness

🔍 Features

Data cleaning & preprocessing

Genre distribution and popularity analysis

Top artists & tracks

Audio feature correlations

Radar charts for genre profiles

Interactive Streamlit dashboard with 4 tabs

🧠 Insights

Pop, Hip-Hop, Rap, Dance, and Latin are the most popular genres.

High energy, danceability, and loudness correlate with higher popularity.

Acoustic and low-energy tracks tend to be less popular.

Popularity is concentrated among a few top artists.

🛠 Project Workflow
Step 1: Data Prep
python eda.py

Step 2: Run Dashboard
streamlit run app.py

⭐ Conclusion

This project highlights global Spotify listening patterns and demonstrates skills in data cleaning, EDA, visualization with Plotly, and Streamlit app development—making it a strong, portfolio-ready data analysis