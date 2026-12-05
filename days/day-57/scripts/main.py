from flask import Flask, render_template
import random
from datetime import datetime
import requests

app = Flask(__name__)
GENDERIZE_URL = "https://api.genderize.io"
AGIFY_URL = "https://api.agify.io"


@app.route("/")
def home():
    random_number = random.randint(1, 10)
    current_year = datetime.now().year
    return render_template("index.html", num=random_number, year=current_year)


@app.route("/guess/<string:name>")
def guess_name(name):
    response = requests.get(url=GENDERIZE_URL, params={"name": name})
    response.raise_for_status()
    data = response.json()

    age_response = requests.get(url=AGIFY_URL, params={"name": name})
    age_response.raise_for_status()
    age_data = age_response.json()
    return render_template("guess.html", name=data["name"], gender=data["gender"], age=age_data["age"])


@app.route("/blog")
def get_blog():
    blog_url = "https://api.npoint.io/c824511e9c291f7aef52"
    response = requests.get(blog_url)
    all_posts = response.json()
    return render_template("blog.html", posts=all_posts)


if __name__ == "__main__":
    app.run(debug=True)
