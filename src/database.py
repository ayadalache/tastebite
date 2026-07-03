"""Simple JSON-file persistence for recipes.

Previously this used `Recipe(**recipe)` to load, which crashed as soon as
it was called: the saved JSON includes a "favorite" key that the Recipe
constructor didn't accept. It now goes through `Recipe.from_dict`, which
also lets the recipe's field order change without breaking loading.
"""
import json
from pathlib import Path
from typing import List

from .models import Recipe

# data/recipes.json, relative to the project root (two levels up from here).
DEFAULT_DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "recipes.json"


class RecipeDatabase:
    def __init__(self, filename: str = None):
        self.filename = Path(filename) if filename else DEFAULT_DATA_FILE

    def load_recipes(self) -> List[Recipe]:
        if not self.filename.exists():
            return []
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)
        except json.JSONDecodeError:
            print(f"Warning: could not parse {self.filename}, starting empty.")
            return []
        return [Recipe.from_dict(item) for item in data]

    def save_recipes(self, recipes: List[Recipe]) -> None:
        self.filename.parent.mkdir(parents=True, exist_ok=True)
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump([r.to_dict() for r in recipes], file, indent=4, ensure_ascii=False)
