import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

# Load the Spotify dataset
print("Loading SpotifyFeatures.xlsx...")
df = pd.read_csv('SpotifyFeatures.csv')

print("\n" + "="*60)
print("SPOTIFY FEATURES EXPLORATORY DATA ANALYSIS")
print("="*60)

# 1. Dataset Overview
print("\n1. DATASET OVERVIEW")
print(f"Shape: {df.shape} (Rows, Columns)")
print(f"\nColumn Names and Types:")
print(df.dtypes)
print(f"\nFirst few rows:")
print(df.head())

# 2. Missing Values
print("\n2. MISSING VALUES")
missing = df.isnull().sum()
print(missing[missing > 0])
if missing.sum() == 0:
    print("No missing values found!")

# 3. Basic Statistics
print("\n3. BASIC STATISTICS")
print(df.describe())

# 4. Genre Analysis
print("\n4. GENRE ANALYSIS")
if 'genre' in df.columns or 'Genre' in df.columns:
    genre_col = 'genre' if 'genre' in df.columns else 'Genre'
    genre_counts = df[genre_col].value_counts()
    print(f"Total Genres: {len(genre_counts)}")
    print(f"Top 10 Genres:\n{genre_counts.head(10)}")
else:
    print("No genre column found")

# 5. Audio Features Analysis
print("\n5. AUDIO FEATURES ANALYSIS")
audio_features = ['energy', 'danceability', 'valence', 'acousticness', 'loudness', 'instrumentalness']
available_features = [f for f in audio_features if f in df.columns]
print(f"Available Audio Features: {available_features}")
if available_features:
    print(df[available_features].describe())

# 6. Identify India vs World tracks (if possible)
print("\n6. CHECKING FOR REGION/COUNTRY INFO")
region_cols = [col for col in df.columns if 'artist' in col.lower() or 'region' in col.lower() or 'country' in col.lower()]
print(f"Possible region/artist columns: {region_cols}")

# 7. Popularity Stats
print("\n7. POPULARITY STATISTICS")
if 'popularity' in df.columns or 'Popularity' in df.columns:
    pop_col = 'popularity' if 'popularity' in df.columns else 'Popularity'
    print(f"Average Popularity: {df[pop_col].mean():.2f}")
    print(f"Max Popularity: {df[pop_col].max()}")
    print(f"Min Popularity: {df[pop_col].min()}")

# 8. Save processed data for Streamlit
print("\n8. PREPARING DATA FOR STREAMLIT APP")
df_processed = df.copy()

# Standardize column names
df_processed.columns = [col.lower().replace(' ', '_') for col in df_processed.columns]

# Save to CSV for faster loading in Streamlit
df_processed.to_csv('spotify_processed.csv', index=False)
print("Processed data saved to 'spotify_processed.csv'")

print("\n" + "="*60)
print("="*60)
