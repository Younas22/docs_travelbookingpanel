# TravelBookingPanel documentation

Source of https://docs.travelbookingpanel.com

Every push to `main` builds the site and publishes it by itself (GitHub Actions, about one minute).

## Change a page

Edit the file in `content/`, for example `content/admin/hotels.md`, and push.

- The top of the file holds the title, the icon and the one-line description.
- Add a screenshot: save it as `static/img/name.webp`, then write `![What it shows](name)` on its own line.
- Add a tip: `!!! tip "Title"`, with the text on the next line, indented by 4 spaces. `note`, `warning` and `danger` work the same way.

## Add a page

1. Create the file in `content/`.
2. Add its path to `nav.json`, in the place where it should appear in the menu.
3. Icons are the SVG files in `icons/`.

## See it on your computer

```
pip install -r requirements.txt
python build.py
python -m http.server -d site 8000
```

The build stops if a link inside the docs is broken.
