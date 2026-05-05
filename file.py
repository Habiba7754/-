import json

def load_movies():
    try:
        with open("movies.json", "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_movies(movies):
    with open("movies.json", "w") as f:
        json.dump(movies, f, indent=4)

def add_movie(movie):
    movies = load_movies()
    movies.append(movie)
    save_movies(movies)