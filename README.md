# TasteBite 🍲

A desktop recipe manager built with [Kivy](https://kivy.org/). Add, search, favorite,
edit and get suggestions for recipes, all stored locally and indexed in a
custom binary search tree for fast, alphabetically-ordered lookups.

<!-- Add a screenshot or short GIF here, e.g.: ![screenshot](docs/screenshot.png) -->

## Features

- **Browse & search** recipes by name, ingredient, menu category, or dietary category
- **Favorites** list
- **Suggest a recipe** from an ingredient you have and/or a category
- **Add / edit / delete** recipes, with changes persisted to disk
- Recipes are kept in memory in a **binary search tree** keyed by name, giving
  O(log n) average insert/search/delete and free alphabetical ordering via
  in-order traversal

## Project structure

```
tastebite/
├── main.py                  # entry point
├── src/
│   ├── app.py                # Kivy App + screen manager wiring
│   ├── models.py             # Recipe data model
│   ├── recipe_bst.py         # binary search tree (search/insert/delete)
│   ├── database.py           # JSON persistence
│   ├── state.py              # shared tree + database instances
│   ├── theme.py               # shared colors, fonts, category lists
│   ├── widgets.py             # shared widgets (CircularButton, popup helper)
│   └── screens/                # one file per screen
├── assets/
│   ├── images/
│   └── fonts/
└── data/
    └── recipes.json          # sample recipe data
```

## Getting started

```bash
pip install -r requirements.txt
python main.py
```

Run it from the project root so the relative asset paths resolve correctly.

## Known limitations

- This is a desktop Kivy app with no automated UI tests (Kivy apps need a
  display/OpenGL context, so this isn't wired into CI). The core logic
  (`models.py`, `recipe_bst.py`, `database.py`) is plain Python and is the
  easiest place to add `pytest` tests if you extend this project.
- `data/recipes.json` is sample data collected before the app's dietary/menu
  categories were finalized, so a few entries (e.g. "Merguez") use category
  values that don't match the current dropdown options. It still loads fine,
  it's just worth knowing if you add tests against it.
- `assets/fonts/Holen Vintage.otf` is a display font bundled with the
  original project files. Double-check you have redistribution rights
  before keeping it in a public repo — if not, swap it out or remove the
  `font_name` references in `src/theme.py`.


## Tech

Python 3, [Kivy](https://kivy.org/) for the UI, JSON for storage — no
external database or network dependency.

## License

MIT — see [LICENSE](LICENSE).
