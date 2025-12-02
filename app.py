from flask import Flask, render_template, request
import pandas as pd
import numpy as np

app = Flask(__name__)

# Load cleaned data
df_combined3 = pd.read_csv("df_combined3.csv")
df2_rules = pd.read_csv("df2_rules.csv")

# Clean Genre column
def clean_genre(x):
    if isinstance(x, list):
        # remove duplicates & strip spaces
        return list(dict.fromkeys([g.strip() for g in x if g.strip()]))
    if isinstance(x, str):
        # Remove brackets/quotes and split
        x = x.strip("[]").replace("'", "").replace('"', '')
        items = [g.strip() for g in x.split(',') if g.strip()]
        return list(dict.fromkeys(items))
    return []

df_combined3['Genre'] = df_combined3['Genre'].apply(clean_genre)

# Explode and one-hot encode for genre
df_exploded = df_combined3.explode('Genre')
df_exploded = df_exploded.drop_duplicates(subset=['Movie', 'Genre'])
df_ohe = pd.crosstab(df_exploded.index, df_exploded['Genre'])
df_final = pd.concat([df_combined3[['Movie']], df_ohe], axis=1)

# Clean genre columns
genre_columns = sorted(df_ohe.columns.str.strip())
genres_clean = genre_columns  # pass to template for dropdown


# Recommendation functions
def recommend_by_genre(user_input):
    selected = [g.strip() for g in user_input.split(',')]
    user_vec = np.zeros(len(genre_columns))
    
    for g in selected:
        for i, col in enumerate(genre_columns):
            if g.lower() == col.lower():  # case-insensitive match
                user_vec[i] = 1

    df_final['score'] = df_final[genre_columns].values.dot(user_vec)
    recs = df_final[df_final['score'] > 0].sort_values(by='score', ascending=False)[['Movie']].head(10)
    return recs['Movie'].tolist()

def recommend_by_previous(user_movies):
    user_movies = [m.strip() for m in user_movies.split(',')]
    rec = []

    for movie in user_movies:
        matched_rules = df2_rules[df2_rules['If'].str.contains(movie, case=False, na=False)]
        for _, row in matched_rules.iterrows():
            then_movies = row['Then'].split(",")  
            for tm in then_movies:
                tm = tm.strip()
                if tm not in user_movies:
                    rec.append((tm, row['Confidence'], row['Lift']))

    final_recommendations = {}
    for movie, conf, lift in rec:
        if movie not in final_recommendations or conf > final_recommendations[movie][0]:
            final_recommendations[movie] = (conf, lift)

    sorted_rec = sorted(
        [(m, v[0], v[1]) for m, v in final_recommendations.items()],
        key=lambda x: x[1],
        reverse=True
    )

    return sorted_rec[:10]


# Routes
@app.route("/")
def index():
    return render_template("index.html", genres=genres_clean)

@app.route("/result", methods=['POST'])
def result():
    mode = request.form.get('mode')
    
    if mode == "genre":
        genre = request.form.get('genre')
        rec = recommend_by_genre(genre)
        title = f"Genre: {genre}"
    else:
        movies = request.form.get('movies')
        recommendations = recommend_by_previous(movies)
        rec = [movie for movie, _, _ in recommendations]
        title = f"Previously Watched: {movies}"
    
    return render_template("result.html", rec=rec, title=title)

if __name__ == "__main__":
    app.run(debug=True)
