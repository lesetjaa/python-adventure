# Notes

## Dynamic Urls

- Use dynamic urls for dynamic websites

```HTML
<link href="{{ url_for('static', filename='css/styles.css') }}" rel="stylesheet" /> {# best practise #}
```

## Using Jinja Include for Render Templates

- Instead of re-writing the same header/navigation bar/footer we can just create a header and footer template which can then be applied to all web pages in your website.

```HTML
{% include "header.html" %}
<body>
    <!-- specific content for the current page goes here -->
</body>
{% include "footer.html" %}
```

**_Instead of every file having the same header and footer:_**
