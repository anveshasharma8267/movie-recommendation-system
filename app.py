import requests
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- API KEY ----------------
api_key = "3d3a620b16dad3bf84663949a62a79fa"


# ---------------- FETCH MOVIES ----------------
def get_movies():
    url = f"https://api.themoviedb.org/3/movie/popular?api_key={api_key}"
    response = requests.get(url, timeout=10)
    data = response.json()

    movies = []

    for movie in data['results']:
        movies.append({
            "title": movie['title'],
            "overview": movie['overview']
        })

    return movies


# Load movies
movies = get_movies()

titles = [m['title'] for m in movies]
overviews = [m['overview'] for m in movies]


# ---------------- ML PART ----------------
vectorizer = TfidfVectorizer(stop_words='english')
vectors = vectorizer.fit_transform(overviews)

similarity = cosine_similarity(vectors)


# ---------------- RECOMMEND FUNCTION ----------------
def recommend(movie_name):
    if movie_name not in titles:
        print("Movie not found in list")
        return

    index = titles.index(movie_name)

    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:6]

    print("\nRecommended Movies:\n")

    for i in scores:
        print(titles[i[0]])


# ---------------- TEST ----------------
print("Available Movies:")
print(titles[:5])   # show some movies

movie_name = input("Enter movie name: ")
recommend(movie_name)

