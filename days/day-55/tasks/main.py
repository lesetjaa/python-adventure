from flask import Flask

app = Flask(__name__)


def make_bold(function):
    def wrapper():
        return f"<b>{function()}</b>"
    return wrapper


def make_underlined(function):
    def wrapper():
        return f"<u>{function()}</u>"
    return wrapper


def make_intalic(function):
    def wrapper():
        return f"<em>{function()}</em>"
    return wrapper


@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"


@app.route("/bye")
@make_bold
@make_intalic
@make_underlined
def say_bye():
    return "Bye!"


if __name__ == "__main__":
    app.run(debug=True)
