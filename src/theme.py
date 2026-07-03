"""Shared design tokens for the TasteBite UI.

Centralizing these means changing the app's palette or font is a one-line
edit here instead of a find-and-replace across every screen.
"""

PRIMARY_COLOR = (38 / 255, 117 / 255, 113 / 255, 1)   # teal - buttons, headings
LIGHT_COLOR = (0.867, 0.996, 0.894, 1)                 # pale mint - welcome screen text
WHITE = (1, 1, 1, 1)
TRANSPARENT = (0, 0, 0, 0)

FONT_DISPLAY = "assets/fonts/Holen Vintage.otf"

MENU_CATEGORIES = ["Main", "Dessert", "Appetizer", "Beverage"]
DIETARY_CATEGORIES = ["Vegetarian", "Vegan", "Gluten-Free", "None"]

SEARCH_FILTERS = [
    "search by name",
    "search by ingredient",
    "search by menu categorie",
    "search by dietary categorie",
]
