# Jisa's Portfolio (Flask)

A one-page portfolio site, built with Python/Flask.

## Run it

```bash
pip install -r requirements.txt
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## Edit the content

Everything you'd want to update — name, bio, education, research
interests, skills, contact links — lives in one place: the `PROFILE`
dictionary at the top of `app.py`. No HTML editing required for text
changes.

Before you publish, fill in real values for:
- `PROFILE["contact"]["email"]`
- `PROFILE["contact"]["linkedin"]`

## Files

```
app.py                  Flask app + all your content
templates/index.html    Page structure
static/css/style.css    Design system (colors, type, layout)
static/img/profile.jpg  Your photo (background blurred)
```

## Design

A "field journal" theme built around your subject — Geography &
Environmental Studies: topographic contour lines as the visual
signature, section labels styled like survey benchmarks (BM·01,
BM·02…), and a coordinate stamp for Rajshahi University. Palette is
sage paper + forest ink with amber (elevation/contour) and sky-blue
(water) accents; type pairs Fraunces (display) with Work Sans (body)
and IBM Plex Mono (data/labels).

## Deploying it for free

Once you're happy with it locally, easy free hosting options for a
small Flask app:
- **PythonAnywhere** — free tier, Flask-friendly, no credit card.
- **Render** — free web service tier, deploys from a GitHub repo.
- **Vercel/Railway** — also workable with a small amount of config.
