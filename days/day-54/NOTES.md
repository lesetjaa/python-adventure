# Notes

- So Far we were only creating basic HTML and CSS websites. This is what we call the frontend, what we get to see.
- To create a website with some functionality it has to have a backend

## Backend

- The backend is the part that does the business logic, calculations and python stuff.
- Fullstack = Frontend + Backend

### Frontend Languages

- HTML
- CSS
- Javascript

### Frontend Frameworks

- React
- Angular

### Backend Languages

- Javascript
- Python
- Java

### Frontend Frameworks

- Node
- Flask
- Django

### What Exactly is the Backend?

There are three components of the backend `client`, `server` and `database`

#### Client

- The user that goes to the browser

#### Server

- A machine that is ready to recieve information over the internet

#### Database

- Information stored for the website

## Web Server with Flask

- A `framework` is a pre-built code structure, that we have to abide by to build our application.
- Unlike a library, a framework calls our code rather than we call a framework's code. All we do is abide by its structure and it does the calling for us

**_Note:_** Do not name files the same name as modules.

```sh
pip install Flask
```

- `pip` allows us to install Python Packages from [Pypi](https://pypi.org/)

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"
```

- `__name__` is a built-in attribute to help us find out what is
  the current class, function, method, descriptor or generator instance

- `__main__` is that we are executing the code in a particular module
  meaning it is not run from an inported module

```python
if __name__ == "__main__":
    main()
```

- `main()` only executes if we run this as a script
- `@app.route("/)` This means when the user goes to the `/` route (home) we show them Hello world, from the function underneath

#### Python Decorator

- A decorator is a function that is going to give a function additional functionality to an existing function.

```python
def add(n, l):
    return n + l

def multiply(n, l):
    return n * l

def calculate(calc_func, n, l):
    return calc_func(n, l)

calculate(add, 1, 2) # returns 3 = 1 + 2
calculate(multiply, 1, 2) # returns 2 = 1 * 2
```

- **_Functions are first-class objects, can be passed around as arguments e.g. int/string/float etc._**

```python
def outer_function():
   print("Im outer")

   def nested_function():
    print("Im inner")

    nested_function() # works, inside scope

nested_function() # doesnt work, outside of scope
```

- **_Functions can also be nested in other functions._**

```python
def outer_function():
    print("Im outer")

    def nested_function():
        print("Im inner")

    return nested_function

inner_func = outer_function() # this will be the inner function
inner_func() # Im inner printed, this became the inner function
```

- **_Functions can also be returned._**

##### Decorator syntax

```python
def delay_decorator(function):
    def wrapper_function():
        time.sleep(2) # sleep before function call
        function()
    return wrapper_function
```

- **_A decorator function is a function that wraps another function and gives the function some additional functionality._**

```py
import time

def say_hello():
    time.sleep(2)
    print("Hello")
```

- what if we want to add a delay to this function
- import time and sleep before printing hello
- **_What if we want to create a bunch of functions and want to add a delay on each of them._**

```python
def say_bye():
    print("Bye")

def say_greetings():
    print("How are you")
```

- Without copying and paste, we can use decorators to make our job easier
- So before we trigger the function in `wrapper_function` we can add the delay
- So now when we decorate a function with `delay_decorator`, then it will delay for 2 seconds before function run

```python
@delay_decorator
def say_bye():
    print("Bye")
```
- Then Now we can simply use an `@` sign and call the delay decorator infront of the methods we want to delay (syntactic sugar)
- `syntactic sugar` - shorthand syntax that makes code easier to read or write without adding new functionality

```python
# without syntactic sugar
decorated_function = delay_decorator(say_greeting)
decorated_function()
```

#### Running Flask App

```sh
export FLASK_APP=main.py # name of file
flask run
```

- basically we are pointing for flask to where our application is.
  **_Note:_** To run the Flask application, we need to export our environment variable

```sh
flask run
 * Serving Flask app 'main.py'
 * Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:5000 # address
Press CTRL+C to quit
```

- This is the address of our website, and it is being served on our computer.
- When we want to get access of a website we have to point towards the IP address of the web page
- Because the application is hosted locally, this is the local IP address of our website

## Command Line (Shell)

- A way of tying in command one line at a time to control out computer
- The `kernel` is the core of the operating system, program that interfaces with the hardware.
- The `shel` is the user interface for us to interact with the `kernal` and in turn with the hardware

### GUI Shells (Graphical User Interface)

- `Finder`, MacOs folder application that allows us to access and find files

### CLI Shells (Command Line Interface)

- `Terminal` application
- Alternative way to interact with the `kernal`

**_Why Use the Command Line?_**

- For Greater Control
- It is easier and faster

```sh
pwd # print working directory
```

- This tells us where we are in the current directory

```sh
ls # list
```

- This lists everything in the current directory

```sh
cd # change directory
cd Desktop/ # goes into the desktop directory
# same as double clicking a folder in finder
```

- We use this to move around in our computer

```sh
mkdir Test # make directory
```

- This creates a folder in the location we are in

```sh
touch main.py
```

- This creates a new file in the current directory

```sh
rm main.py # remove
```

- This deletes the file in the current directory

```sh
cd ..
```

- this takes us to the parent folder
  **_Note:_** we cannot delete a folder we are inside of

```sh
rm -rf Test/ # force remove flag
```

- We add a force remove flag to delete a folder recursively
  **_Note:_** be careful of what you delete, it does not reconfim and deletes permanently
