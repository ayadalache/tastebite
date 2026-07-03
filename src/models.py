"""Data model for a single recipe.

A Recipe is a plain data holder: the app logic (search, storage, display)
lives elsewhere. Keeping it dependency-free makes it easy to unit test.
"""
from dataclasses import dataclass, field
from typing import List


@dataclass
class Recipe:
    name: str
    menu: str            # e.g. "Main", "Dessert", "Appetizer", "Beverage"
    dietary: str          # e.g. "Vegetarian", "Vegan", "Gluten-Free", "None"
    ingredients: List[str]
    instructions: str
    is_favorite: bool = False

    def to_dict(self) -> dict:
        """Serialize this recipe to a plain dict, ready for `json.dump`."""
        return {
            "name": self.name,
            "menu": self.menu,
            "dietary": self.dietary,
            "ingredients": self.ingredients,
            "instructions": self.instructions,
            "favorite": self.is_favorite,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Recipe":
        """Build a Recipe from a dict loaded via `json.load`.

        Uses `.get` for the favorite flag so older data files (saved before
        that field existed) still load without a KeyError.
        """
        return cls(
            name=data["name"],
            menu=data["menu"],
            dietary=data["dietary"],
            ingredients=data["ingredients"],
            instructions=data["instructions"],
            is_favorite=data.get("favorite", False),
        )
