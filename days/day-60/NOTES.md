# Notes

## Form requirements for sending data

- To get information from the `HTML Form`, we first need to specify the action and method of the form

```HTML
<form action="/action_page.php" method="get">
```

- The `method` attribute specifies how to send form-data (the form-data is sent to the page specified in the action attribute).
- The `action` attribute specifies where to send the form-data when a form is submitted.
- The form-data can be sent as URL variables (with method="get") or as HTTP post transaction (with method="post").

**_Also, it can be dynamically generated with url_for_**

```HTML
<form action="{‌{ url_for('receive_data') }}" method="post">
```

### Input requirements

- To be able to get the form-data, we also need to have the `name` attribute in out inputs

```HTML
<input type="text" placeholder="name" name="username">
<input type="text" placeholder="password" name="password">
```

- Then we can create a decorator in our python server that will trigger a method when it receives a `POST` request

```python
# We can also have more methods on one route
@app.route("/login", methods=["POST"])
def recieve_data():
    return "Hello"
```

## Get data from Form

- Flask has a `request` method which we can use to access the parameters of the request that was made to our server.

```python
from flask import request

request.form['username']
request.form['password']
```
