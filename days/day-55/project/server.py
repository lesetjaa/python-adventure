from flask import Flask
from random import randint

random_number = randint(0, 9)
app = Flask(__name__)


@app.route("/")
def root():
    return "<h1>Guess a number between 0 and 9</h1>"\
        "<img src='https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNmdlZTZvdXY2YmpoMzhmeW5idDV0N3Y5a2w0ZmUzaTZlM2YzMnJ1NiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/VplOPZ7BD85nT9lhMf/giphy.gif'>"


@app.route("/<int:guessed_number>")
def correct_number_url(guessed_number):
    if guessed_number < random_number:
        return "<h1 style='color: red'>Too low, try again!</h1>"\
            "<img src='https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZmpoMzRtODNhMHFteGJpdjNrM20zMjVjeGE0enpyNDRuZGZwbGpydSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/BaXZhPYWMJ1nWfbSk6/giphy.gif'>"

    elif guessed_number > random_number:
        return "<h1 style='color: purple'>Too high, try again!</h1>"\
            "<img src='https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExdHI3aHFlNmVoc3Bycmp1bGdyaW4wZDg5b2d3cnN6a3Jka21iczlkZCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/I1faV79waXwB34k4RS/giphy.gif'>"

    return "<h1 style='color: green'>You found me!</h1>"\
        "<img src='https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZGZmYWtkZnU1YzVlN3NmcW40dTY0dDJjZWt4dTB2cmh1NDRtYzNkZyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/3o7abKhOpu0NwenH3O/giphy.gif'>"


if __name__ == "__main__":
    app.run(debug=True)
