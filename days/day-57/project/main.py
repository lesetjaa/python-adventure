from flask import Flask, render_template
import requests
from post import Post

blog_url = "https://api.npoint.io/c824511e9c291f7aef52"
response = requests.get(blog_url)
all_posts = response.json()
blog_posts = [Post(post["id"], post["title"], post["subtitle"],post["body"]) for post in all_posts]

app = Flask(__name__)


@app.route('/')
def home():
    return render_template("index.html", posts=blog_posts)


@app.route("/post/<int:blog_id>")
def post(blog_id):
    requested_post = None
    for post in all_posts:
        if post["id"] == blog_id:
            requested_post = post
    return render_template("post.html", post=requested_post)


if __name__ == "__main__":
    app.run(debug=True)
