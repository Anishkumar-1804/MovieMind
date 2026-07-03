import pandas as pd
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import joblib

def train_and_save_model():
    print("Loading dataset...")
    df = pd.read_csv('data/indian_movies.csv')
    
    # Fill any NaNs
    df.fillna('', inplace=True)
    
    # Create a combined feature column for content-based filtering
    # We will combine genres, director, cast, and overview
    print("Extracting features...")
    df['combined_features'] = df['genre'] + " " + df['director'] + " " + df['cast'] + " " + df['overview']
    
    # Initialize TF-IDF Vectorizer
    # We remove stop words to focus on meaningful words
    tfidf = TfidfVectorizer(stop_words='english')
    
    # Fit and transform the data
    print("Training TF-IDF model and computing cosine similarity...")
    tfidf_matrix = tfidf.fit_transform(df['combined_features'])
    
    # Compute the cosine similarity matrix
    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
    
    # Ensure models directory exists
    os.makedirs('models', exist_ok=True)
    
    # Save the dataframe and similarity matrix
    print("Saving models to disk...")
    joblib.dump(df, 'models/movies_df.pkl')
    joblib.dump(cosine_sim, 'models/cosine_sim.pkl')
    
    print("Model training complete! Artifacts saved in 'models/'.")

if __name__ == "__main__":
    train_and_save_model()
