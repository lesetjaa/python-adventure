from flask import Flask, render_template, request
from dotenv import load_dotenv
import requests
import smtplib
import os

load_dotenv()

EMAIL = os.environ["EMAIL"]
PASSWORD = os.environ["PASSWORD"]
TO_EMAIL = os.environ["TO_EMAIL"]

# USE YOUR OWN npoint LINK! ADD AN IMAGE URL FOR YOUR POST. 👇
posts = requests.get("https://api.npoint.io/c790b4d5cab58020d391").json()

app = Flask(__name__)


def send_email(name, email, phone_n, message):
    email_message = f"Subject: New contact form message\n\nName: {name}\nEmail: {email}\nPhone: {phone_n}\nMessage: {message}"
    with smtplib.SMTP('smtp.gmail.com') as connection:
        connection.starttls()
        connection.login(user=EMAIL, password=PASSWORD)
        connection.sendmail(
            msg=email_message,
            from_addr=EMAIL,
            to_addrs=TO_EMAIL,
        )
        print("✅ Message sent!")


@app.route('/')
def get_all_posts():
    return render_template("index.html", all_posts=posts)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    posted = False
    if request.method == "GET":
        return render_template("contact.html")

    posted = True
    data = request.form
    user_name = data["name"]
    user_email = data["email"]
    user_number = data["phone"]
    user_msg = data["message"]

    send_email(user_name, user_email, user_number, user_msg)
    return render_template("contact.html", success=posted)


@app.route("/post/<int:index>")
def show_post(index):
    requested_post = None
    for blog_post in posts:
        if blog_post["id"] == index:
            requested_post = blog_post
    return render_template("post.html", post=requested_post)


# @app.route("/form-entry", methods=["POST"])
# def receive_data():
#     return "<h1>Successfully sent your message</h1>"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
