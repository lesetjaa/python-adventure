from flask import Flask
# import random


app = Flask(__name__)
print(__name__)  # __main__
# print(random.__name__) # random


@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/bye")
def say_bye():
    return "Bye World!"

if __name__ == "__main__":
    app.run()  # does the same this as flask run without exporting
