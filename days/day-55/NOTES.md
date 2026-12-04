# Notes

## Parsing URLs

- If a user types in `https://www.mywebsite.com/lesetja`, to get hold of the information in the path `lesetja`

```python
# Routing
@app.route("/")
def index():
    return "Hello World"
```

- This is basic routing, when a user go to the route `/`, we show them `Hello World`
- **_If we wanted to create a variable for our route, e.g. greating them at with their name at route `/<their name>`_**

```python
@app.route("/username/<variable_name>")
def greet(variable_name):
    return f"Hello {variable_name}"
```

- We use `variable rules`, we add sections to our URL by marking sections with `<variable_name>`
- The function will recieve the `<variable_name>` as a keyword argument

- **Note:** To allow changes to file take effect without quiting and rerunning the server, turn debug mode on

```python
if __name__ == "__main__":
    app.run(debug=True)
```

### Flask Debug View

- If the syntax code looks good but there seems to be an error, it will show the the `Flask Debug View`
- `Flask Debug View` tells us the issue with our code

- **We can also open the Flask Debugger**
  ![How to Access Flask Debugger](./images/Error-page.jpg)

- **Enter the Debugegr PIN from the terminal**
  ![PIN request Popup](./images/PIN-request-popup.png)

- **After entering the PIN, we get a console that is live on the error line, not further**
  ![Console on error page](./images/Console.png)

- Now we can print the variables it could access on that line

```sh
[console ready]
>>> name
'lesetja'
>>>
```

**_Note:_** we can also add paths after the `<variable_name>`

```python
@app.route("/usernames/<name>/1")
```

### Converter Variable Rules

```python
@app.route("/username/<string:name>")
@app.route("/username/<name>/<int:number>")
```

- **_To keep the entire path, we have to specify that it is a path using the converter rules_**

```python
@app.route("/username/<path:name>")
```

- If the user goes to `/username/lesetja/1`, the name variable will be `lesetja/1`

## Rendering HTML

- Flask does accept HTML in the return functions, e.g. function return: `return <h1>Hello World</h1>`
- We can also use HTML attributes e.g. `return <h1 style="text-align: center">Hello World</h1>`

## Advanced Decorators with \*args and \*\*kwargs

Analogy: The Gift Box \
Original Function: The actual gift. \
Decorator: The gift-wrapping service. \
Wrapper Function: The wrapping paper, ribbon, and bow. \
`*args`, `**kwargs`: Handles any item (gift) you give the wrapper. \
Returning the Wrapper: Giving you back the wrapped gift, not just the unwrapped gift or a receipt (the service's internal notes).
