from flask import Flask, render_template, abort

app = Flask(__name__)

# Dummy movie data (you can edit this)
movies = [
    {
        "id": 1,
        "title": "Inception",
        "year": 2010,
        "rating": "8.8",
        "duration": "2h 28m",
        "genre": "Sci-Fi, Action",
        "row": "Trending Now",
        "description": "A thief who steals corporate secrets through dream-sharing technology is given a chance at redemption.",
    },
    {
        "id": 2,
        "title": "The Dark Knight",
        "year": 2008,
        "rating": "9.0",
        "duration": "2h 32m",
        "genre": "Action, Crime, Drama",
        "row": "Trending Now",
        "description": "Batman faces the Joker, a criminal mastermind who plunges Gotham into chaos.",
    },
    {
        "id": 3,
        "title": "Interstellar",
        "year": 2014,
        "rating": "8.6",
        "duration": "2h 49m",
        "genre": "Sci-Fi, Adventure, Drama",
        "row": "Top Picks For You",
        "description": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
    },
    {
        "id": 4,
        "title": "Money Heist",
        "year": 2017,
        "rating": "8.2",
        "duration": "5 Seasons",
        "genre": "Crime, Thriller",
        "row": "Popular on Netflix",
        "description": "A criminal mastermind and his crew carry out heists on Spain's Royal Mint and Bank.",
    },
    {
        "id": 5,
        "title": "Stranger Things",
        "year": 2016,
        "rating": "8.7",
        "duration": "4 Seasons",
        "genre": "Sci-Fi, Horror",
        "row": "Popular on Netflix",
        "description": "Kids in a small town face supernatural forces and secret government experiments.",
    },
    {
        "id": 6,
        "title": "Avatar: The Way of Water",
        "year": 2022,
        "rating": "7.6",
        "duration": "3h 12m",
        "genre": "Adventure, Fantasy",
        "row": "New Releases",
        "description": "Jake Sully and Neytiri protect their family as a new threat returns to Pandora.",
    },
]

def build_rows(movie_list):
    rows = {}
    for movie in movie_list:
        rows.setdefault(movie["row"], []).append(movie)
    return rows


@app.route("/")
def home():
    rows = build_rows(movies)
    return render_template("index.html", rows=rows)


@app.route("/movie/<int:movie_id>")
def movie_detail(movie_id):
    movie = next((m for m in movies if m["id"] == movie_id), None)
    if not movie:
        abort(404)
    return render_template("movie.html", movie=movie)


@app.route("/login")
def login():
    return render_template("login.html")


if __name__ == "__main__":
    # Install flask first: pip install flask
    app.run(debug=True)
