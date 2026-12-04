# Notes

## Rendering HTML Files

```py
from flask import render_templates

@app.route("/")
def hello():
    return render_templates('filename.html')
```

- **Firstly**, our HTML files has to be in the `templates` folder
- Use the `render_templates` method from flask module to render templates

## Rendering Static Files

**_Note:_** 404 errors will appear in the Developer Tools Console without this

```HTML
<img src="static/angela.png" alt="angela profile picture">
```

- **Firstly**, our Image files has to be in the `static` folder
- the `source (src)` should point to where the image file is

**Important:** Chrome caches static files. So if you change property values in css, the changes won't take effect
We need to hot reload our website on Chrome

_Editing in Chrome:_ Use the developer tools console and type `document.body.contentEditable=true` to enable edit features\
_Saving edited content in Chrome:_ After making edits, we need to save the file from chrome (left click, save as)
