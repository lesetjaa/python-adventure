# Notes

## Jinja (Templating Language)

- Jinja is a templating Language for Python
- It allows us to use syntax inorder to specify which parts should be evaluated as Python Code

```HTML
<!-- Flask rendered HTML file -->

<h1>5 * 6</h1> <!-- This will be '5 * 6' on our web page -->

<h1>{{ 5 * 6 }}</h1> <!-- This will be '30' on our web page -->
```

- In the rendered file, we can use `{{ }}` syntax to specify which part is python's to execute
- `5 * 6` will be checked by Python since it is wrapped in `{{ }}` (curly brackets) and the `value` will be displayed on the webpage

## Working with imports

```py
import random
...
    random_number = random.randint(1, 10)
    return render_template("index.html", num=random_number)
```

```HTML
<!-- Random number generated with random module -->
<h3>Random number: {{ num }}</h3>
```

- In this case we want to write our code in python
- We send the `random_number` to our HTML file and incorporate it into the template when we render it
- In the `render_template` method, after the first parameter, we can add keyword arguments to send over to our rendered HTML file
- Then we can access the variable in HTML, in `{{ }}` (curly Brackets) displaying the value

## More markups

- `{{ }}` these are for single line expressions

```HTML
    {% for blog_post in posts: %}
        <h1>{{ blog_post["title"] }}</h1>
        <h2>{{ blog_post["subtitle"] }}</h2>
    {% endfor %}
```

- For multi line statements like a for loop, we use `{% %}` for each of the lines
- \***\*We also have to specify where the for loop ends\*\***, we use `{% endfor %}` to end the for loop

```HTML
{% if kenny.sick %}
    Kenny is sick.
{% elif kenny.dead %}
    You killed Kenny!  You bastard!!!
{% else %}
    Kenny looks okay --- so far
{% endif %}
```

- We also use them for `if statements`

## URL Building

- Linking a page using Jinja templating

```HTML
<a href="{{ url_for(<Function_name>)} }">Go to Blog</a>
```

- Jinja has a method called `url_for`, we use it to link to python function `(Function_name) `in our Flask server
- The function for handling a route

```HTML
<a href="{{ url_for(<Function_name>, kwarg=value)} }">Go to Blog</a>
<a href="{{ url_for('get_blog', 3) }}">Go to Blog</a> <!--`3` will be passed to the get_blog function -->
```

- We can also add some parameters for our function
- To add them for our function, we use `**kwargs` in the `url_for` method, just like we did for [`render_template`](#working-with-imports)
