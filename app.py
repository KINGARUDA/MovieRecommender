from flask import Flask, request, render_template
import utills

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/movierecommender", methods=["GET"])
def movie_recommend():
    movie = request.args.get("movie")
    k = request.args.get("k", default=5, type=int)

    if not movie:
        return "Movie name is required", 400

    result = utills.Recommender(movie, k)
    return "<br>".join(result)

if __name__ == "__main__":
    app.run(debug=True)
