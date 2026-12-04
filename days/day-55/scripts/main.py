from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"


@app.route("/bye")
def bye():
    return "<p>Bye!</p>"


@app.route("/username/<name>")
def greet(name):
    # return f"Hello {name + 12}!"
    return f"Hello {name}!"


@app.route("/inline_rendering")
def inline():
    return '<h1 style="text-align: center">Hello World</h1>'


if __name__ == "__main__":
    app.run(debug=True)
