import streamlit as st
import joblib
import pandas as pd
import os

# Set up page configuration with Bluish Theme specifics
st.set_page_config(page_title="MovieMind 🎬", layout="wide", initial_sidebar_state="collapsed")

# Cache the model loading to prevent reloading the large 10,000 item models on every interaction
@st.cache_resource
def load_models():
    df = joblib.load('models/movies_df.pkl')
    cosine_sim = joblib.load('models/cosine_sim.pkl')
    return df, cosine_sim

# Define helper function to get recommendations
def get_recommendations(title, cosine_sim, df, num_recs=5):
    try:
        idx = df.index[df['title'] == title].tolist()[0]
        sim_scores = list(enumerate(cosine_sim[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores = sim_scores[1:num_recs+1]
        movie_indices = [i[0] for i in sim_scores]
        return df.iloc[movie_indices]
    except Exception as e:
        st.error(f"Error fetching recommendations: {e}")
        return pd.DataFrame()

def generate_reason(target_row, rec_row):
    reasons = []
    
    # Check Director
    if target_row['director'] == rec_row['director']:
        reasons.append(f"Directed by **{target_row['director']}**")
        
    # Check Genres
    target_genres = set([g.strip() for g in target_row['genre'].split(',')])
    rec_genres = set([g.strip() for g in rec_row['genre'].split(',')])
    shared_genres = target_genres.intersection(rec_genres)
    if shared_genres:
        reasons.append(f"Similar genres (**{', '.join(shared_genres)}**)")
        
    # Check Cast
    target_cast = set([c.strip() for c in target_row['cast'].split(',')])
    rec_cast = set([c.strip() for c in rec_row['cast'].split(',')])
    shared_cast = target_cast.intersection(rec_cast)
    if shared_cast:
        reasons.append(f"Features **{', '.join(shared_cast)}**")
        
    if not reasons:
        reasons.append("Similar thematic elements in the plot and overview")
        
    return " • ".join(reasons)

# Main Application
def main():
    st.title("🎬 MovieMind: Movie Recommendation System")
    st.markdown("### Discover your next favorite Indian movie using Machine Learning.")
    st.markdown("---")
    
    # Load Models
    with st.spinner("Loading 10,000 movies and ML models..."):
        try:
            df, cosine_sim = load_models()
        except Exception as e:
            st.error(f"Model files not found! Please run `python src/train_model.py` first. Error: {e}")
            st.stop()

    # Move from Sidebar to Header
    st.header("🔍 Find Recommendations")
    col1, col2 = st.columns([3, 1])
    with col1:
        movie_list = df['title'].tolist()
        selected_movie = st.selectbox("Select a movie you like:", movie_list)
    with col2:
        num_recommendations = st.number_input("Number of recommendations", min_value=1, max_value=10, value=5)
        
    if st.button("Get Recommendations", type="primary"):
        st.markdown("---")
        st.subheader(f"Because you liked **{selected_movie}**, you might also enjoy:")
        
        recs = get_recommendations(selected_movie, cosine_sim, df, num_recs=num_recommendations)
        target_movie_row = df[df['title'] == selected_movie].iloc[0]
        
        if not recs.empty:
            for i, row in recs.iterrows():
                with st.container():
                    st.markdown(f"#### {row['title']}")
                    st.caption(f"**Genre:** {row['genre']} | **Director:** {row['director']}")
                    
                    # Why you might like this
                    reason = generate_reason(target_movie_row, row)
                    st.info(f"💡 **Why you might like this:** {reason}")
                    
                    st.write(row['overview'])
                    st.markdown(f"**Cast:** {row['cast']}")
                    st.divider()
        else:
            st.warning("No recommendations found.")

    st.markdown("---")
    
    # Details about Dataset and Model
    st.header("📊 About the System")
    tab1, tab2 = st.tabs(["Dataset Details", "Model Details"])
    
    with tab1:
        st.markdown('''
        **Dataset Information:**
        - **Total Movies:** 10,000 entries
        - **Focus:** ~80% Tamil cinema, 20% other Indian cinema (Hindi, etc.)
        - **Features Used:** Title, Genre, Director, Cast, and Plot Overview.
        - **Source:** Procedurally generated synthetic dataset designed to emulate real-world metadata patterns, avoiding copyright issues while providing a robust scale for machine learning algorithms.
        ''')
        st.dataframe(df[['title', 'genre', 'director', 'cast']].head(5), use_container_width=True)
        
    with tab2:
        st.markdown('''
        **Machine Learning Model:**
        - **Algorithm:** Content-Based Filtering
        - **Vectorization:** TF-IDF (Term Frequency-Inverse Document Frequency)
          - *How it works:* We combine the movie's genre, director, cast, and plot into a single "document" and convert these words into numerical vectors. TF-IDF gives higher weight to unique words that define a movie specifically.
        - **Similarity Metric:** Cosine Similarity
          - *How it works:* We measure the cosine of the angle between two movie vectors in a multi-dimensional space. A score closer to 1 means the movies are highly similar in their content.
        - **Performance:** Model artifacts are pre-computed and cached in-memory to provide lightning-fast, real-time recommendations across all 10,000 data points.
        ''')

if __name__ == "__main__":
    main()
