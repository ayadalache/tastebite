"""Shared, app-wide state: the in-memory recipe index and its persistence layer.

Screens import `tree` and `db` from here instead of each keeping their own
reference, so there is exactly one source of truth for "what recipes exist
right now".
"""
from .database import RecipeDatabase
from .recipe_bst import RecipeBST

tree = RecipeBST()
db = RecipeDatabase()


def load_recipes_from_disk() -> None:
    """Populate `tree` from disk. Called once, when the app starts."""
    for recipe in db.load_recipes():
        tree.insert(recipe)


def persist() -> None:
    """Write the current state of `tree` back to disk."""
    db.save_recipes(tree.get_all_recipes())
