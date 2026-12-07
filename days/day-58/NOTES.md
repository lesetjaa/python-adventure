# Notes

## Bootstrap

- This is a css `framework` used to create front-end designs with pre made `components` and `styling`.
- The framework is pre made css files which we can include in our `Application`
- This is done by adding a few classes to an HTML

```HTML
<ul class="nav nav-pills">
    <li>
        <button class="nav-link active rounded-5"
        >Home</button>
    </li>
</ul>
```

- by addding these classes, which are `already defined and styled` in bootstrap, we get a better looking button / nav elements
- all we need to king is which classes to add to our HTML

### Upsides with using css frameworks

- Easy and Fast to use
- We get a lot of pre built components
- We get consistant styling across our website
- Good browser compatability

### Downsides with using css frameworks

- Class bloat, elements get overloaded with long lists of CSS classes
- Customization, we have no full control over every pixel

### When to use css frameworks

- When building mobile first responsive website to put online very quickly
- Simple website with minimum control of everything

## How to use it

- We include a `cdn` link\
  **_Content Delivery Network (CDN):_** a URL that serves files like JavaScript libraries, CSS stylesheets from a Content Delivery Network's nearest edge server rather than a single origin server\
  **_Or:_** a link tag\

### How to add them to the HTML file

```HTML
<head>
    <!-- For Bootstrap's CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX" crossorigin="anonymous">
</head>
<body>
    <h1>Hello, world!</h1>
    <!-- To include fuctionality for elements like drop-down menus -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js" integrity="sha384-WyOxWvTyr1QaMPfiPJSv76iReVthorl5uWlFtZPyK0IEB0hGzo9y5Bp9mYanr8Bu" crossorigin="anonymous"></script>
</body>
</html>
```

- Also, if we want to `override` elements using any method of adding css to the HTML file, it needs to be after the `Bootstrap link`

## Bootstrap 12 column layout system

- The 12 column layout system is made up of 3 components
  - **_first one is a div of class container_**
  - **_second is another div of class row_**
  - **_thirdly is our items_**

```HTML
<div class="container">
    <div class="row">
        <div class="col">Hello</div>
    </div>
</div>
```

**_Note:_** we can use other container keywords like `container-md` to specify which point we want our container to be `100%` of the width of the screen

### Sized columns

- Instead of having `col` as the class, we can set the class as e.g. `col-2` to occupy 2 out of 12 bootstrap columns for a single column

```HTML
<div class="container">
    <div class="row">
        <div class="col-2"></div>
        <div class="col-4"></div>
        <div class="col-6"></div>
    </div>
</div>
```

### Bootstrap breakpoints

- They are specific screen width thresholds used in CSS media queries to change how your layout looks across phones, tablets, laptops, and desktops
- breakpoint `col-md-6`, makes a column half-width starting at `768px` and keeps it that way on lg, xl, and xxl unless you override it.

```HTML
<!-- example -->
<div class="container">
    <div class="row">
        <div class="col-sm-2"></div> <!-- 2 -->
        <div class="col-sm-4"></div> <!-- 4 -->
        <div class="col-sm-6"></div> <!-- 6 -->
    </div>
</div>
```

- Here we are saying for a `small screen` and above we want the dimension ration to be 2, 4 and 6 respectiverly
- For `smaller screens` they are not defined, they will all go to 100% width

```HTML
<div class="col-sm-12 col-md-8 col-lg-4"></div>
```

- We can also have multiple breakpoints
  - 12 for small screen (100%, bootstrap has 12 columns), 8 for medium screen and 4 for large and bigger screens

```HTML
<div class="col-2"></div>
<div class="col-4"></div>
<div class="col"></div>

<!-- Other -->
<div class="col-6 col-md-4"></div>
<div class="col-6 col-md-4"></div>
<div class="col-6 col-md-4"></div>
```

- We can also `mix and match`

## Bootstrap Components

**Buttons**

- To give buttons a particular color, bootstrap has predefined colors.
- Simply using their name will give us access to that color

```HTML
<button type="button" class="btn btn-primary">Primary</button> <!-- Blue color -->
<button type="button" class="btn btn-secondary">Secondary</button> <!-- Grey color -->
<button type="button" class="btn btn-success">Sucess</button> <!-- Green color -->

<button type="button" class="btn btn-link">Link</button> <!-- Link -->
```

### Bootstrap SVGs

- Bootstrap also has free to use svgs

```HTML
<!-- This svg comes from Bootstrap -->
<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-gift" viewBox="0 0 16 16">
  <path d="M3 2.5a2.5 2.5 0 0 1 5 0 2.5 2.5 0 0 1 5 0v.006c0 .07 0 .27-.038.494H15a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1v7.5a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 1 14.5V7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h2.038A3 3 0 0 1 3 2.506zm1.068.5H7v-.5a1.5 1.5 0 1 0-3 0c0 .085.002.274.045.43zM9 3h2.932l.023-.07c.043-.156.045-.345.045-.43a1.5 1.5 0 0 0-3 0zM1 4v2h6V4zm8 0v2h6V4zm5 3H9v8h4.5a.5.5 0 0 0 .5-.5zm-7 8V7H2v7.5a.5.5 0 0 0 .5.5z"/>
</svg>
```

**_Note:_** Bootstrap examples also use some custom css for parts of their webpage\
In the Developer Tools, Bootstrap main css is named `utilities.scss`\
At times it will have another special file for that page e.g. `features.css` which is resposible for more customization of the page\

## Spacing

- Spacing utilities are responsive shorthand classes that control an element's margin and padding without writing custom CSS.

```HTML
<!-- Format/Notation: -->
<div class="(property)(sides)-(size) for xs"></div>
<div class="(property)(sides)-(breakpoint)-(size) for sm+"></div>

<div class="md:col-3"></div>

```

### Responsive Breakpoint Syntax (Major Change)

- Breakpoints move to the front of the class with a colon (:), matching Tailwind-style syntax:
  - All screens (xs and up). {property}{sides}-{size} (e.g., mt-4)
  - Responsive (sm, md, lg, xl, 2xl). {breakpoint}:{property}{sides}-{size} (e.g., md:mt-4, 2xl:px-8) (Note: xxl is now 2xl).

### Properties & Logical Sides

- Bootstrap 6 maps sides directly to CSS logical properties:
  - m / p. Margin (m) and Padding (p).
  - t / b. Block-start (top) and block-end (bottom).
  - s / e. Inline-start (left in LTR) and inline-end (right in LTR).
  - x / y. Inline axis (left & right) and block axis (top & bottom).
  - Blank. All four sides (e.g., p-5).
  - space-x / space-y (New in v6). Adds margin-inline-end (space-x-{size}) or margin-block-end (space-y-{size}) between all direct child elements except the last one (e.g., space-y-4 md:space-y-0 md:space-x-4).
  - gap / row-gap / column-gap. Uses the exact same 0–12 scale and prefix syntax (e.g., gap-4, lg:row-gap-6).

### Expanded Size Scale (0–12)

The default $spacers map expands from 6 steps (0–5) to 13 steps (0–12) based on $spacer = 1rem (16px):

- Size Multiplier Default Value
  - `0` - 0 0 (0px)
  - `1` - $spacer \* .25 0.25rem (4px)
  - `2` - $spacer \* .375 0.375rem (6px)
  - `3` - $spacer \* .5 0.5rem (8px)
  - `4` - $spacer \* .75 0.75rem (12px)
  - `5` - $spacer \* 1 1rem (16px)
  - `6` - $spacer \* 1.25 1.25rem (20px)
  - `7` - $spacer \* 1.5 1.5rem (24px)
  - `8` - $spacer \* 1.75 1.75rem (28px)
  - `9` - $spacer \* 2 2rem (32px)
  - `10` - $spacer \* 2.25 2.25rem (36px)
  - `11` - $spacer \* 2.5 2.5rem (40px)
  - `12` - $spacer \* 3 3rem (48px)
  - `auto` - auto Available on margin utilities (e.g., mx-auto, md:ms-auto)

## Modes that switch

- To add Dark Mode to our HTML, flipping the entire project theme to the opposite color

```HTML
<html lang="en" data-bs-theme="dark">
```
