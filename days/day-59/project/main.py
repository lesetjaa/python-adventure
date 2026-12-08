from flask import Flask, render_template
from post import Post
import requests

app = Flask(__name__)
URL = "https://api.npoint.io/2525b7c9201b8d10a8b3"

response = requests.get(url=URL)
data = response.json()
print(data)
all_posts = [Post(
    post['id'],
    post['title'],
    post['subtitle'],
    post['body'],
    post['author'],
    post['date']
) for post in data]


@app.route("/")
def home():
    return render_template("index.html", posts=all_posts)


@app.route("/about")
def about():
    return render_template('about.html')


@app.route("/contact")
def contact():
    return render_template('contact.html')


@app.route("/post/<post_id>")
def post(post_id):
    requested_post = None
    for current_post in all_posts:
        if int(current_post.id) == int(post_id):
            requested_post = current_post
    return render_template("post.html", post=requested_post)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
