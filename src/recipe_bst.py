"""A binary search tree of recipes, keyed and ordered by recipe name.

This is the in-memory index the app searches, sorts and favorites against.
Persistence to disk is handled separately by `RecipeDatabase`.
"""
from typing import List, Optional

from .models import Recipe


class _Node:
    """Internal tree node. Not meant to be used outside this module."""

    __slots__ = ("recipe", "left", "right")

    def __init__(self, recipe: Recipe):
        self.recipe = recipe
        self.left: Optional["_Node"] = None
        self.right: Optional["_Node"] = None


class RecipeBST:
    def __init__(self):
        self.root: Optional[_Node] = None
        # Maps the search-screen's filter labels to the matching method,
        # so `search()` doesn't need a long if/elif chain.
        self._filters = {
            "search by name": self.search_by_name,
            "search by ingredient": self.search_by_ingredient,
            "search by menu categorie": self.search_by_menu,
            "search by dietary categorie": self.search_by_dietary,
        }

    # -- insertion / deletion -------------------------------------------------

    def insert(self, recipe: Recipe) -> None:
        if self.root is None:
            self.root = _Node(recipe)
        else:
            self._insert_recursive(self.root, recipe)

    def _insert_recursive(self, node: _Node, recipe: Recipe) -> None:
        if recipe.name < node.recipe.name:
            if node.left is None:
                node.left = _Node(recipe)
            else:
                self._insert_recursive(node.left, recipe)
        elif recipe.name > node.recipe.name:
            if node.right is None:
                node.right = _Node(recipe)
            else:
                self._insert_recursive(node.right, recipe)
        # Equal names are treated as "already present" and ignored, since
        # `name` is the tree's unique key.

    def delete(self, recipe: Recipe) -> Optional[Recipe]:
        self.root, deleted_recipe = self._delete_recursive(self.root, recipe.name)
        return deleted_recipe

    def _delete_recursive(self, node: Optional[_Node], name: str):
        if node is None:
            return node, None
        if name < node.recipe.name:
            node.left, deleted_recipe = self._delete_recursive(node.left, name)
        elif name > node.recipe.name:
            node.right, deleted_recipe = self._delete_recursive(node.right, name)
        else:
            deleted_recipe = node.recipe
            if node.left is None:
                return node.right, deleted_recipe
            if node.right is None:
                return node.left, deleted_recipe
            # Two children: replace with the in-order successor (smallest
            # node in the right subtree), then delete that successor.
            successor = self._find_min(node.right)
            node.recipe = successor.recipe
            node.right, _ = self._delete_recursive(node.right, successor.recipe.name)
        return node, deleted_recipe

    def _find_min(self, node: _Node) -> _Node:
        while node.left is not None:
            node = node.left
        return node

    # -- search -----------------------------------------------------------

    def search(self, filter_label: str, term: str) -> List[Recipe]:
        """Dispatch to the right search method based on the UI's filter label."""
        handler = self._filters.get(filter_label)
        return handler(term) if handler else []

    def search_by_name(self, name: str) -> List[Recipe]:
        matches: List[Recipe] = []
        self._search_by_name(self.root, name.strip().lower(), matches)
        return matches

    def _search_by_name(self, node, name, matches):
        if node is None:
            return
        if name in node.recipe.name.lower():
            matches.append(node.recipe)
        self._search_by_name(node.left, name, matches)
        self._search_by_name(node.right, name, matches)

    def search_by_ingredient(self, ingredient: str) -> List[Recipe]:
        matches: List[Recipe] = []
        self._search_by_ingredient(self.root, ingredient.strip().lower(), matches)
        return matches

    def _search_by_ingredient(self, node, ingredient, matches):
        if node is None:
            return
        recipe_ingredients = (ing.strip().lower() for ing in node.recipe.ingredients)
        if ingredient in recipe_ingredients:
            matches.append(node.recipe)
        self._search_by_ingredient(node.left, ingredient, matches)
        self._search_by_ingredient(node.right, ingredient, matches)

    def search_by_dietary(self, dietary: str) -> List[Recipe]:
        matches: List[Recipe] = []
        self._search_by_dietary(self.root, dietary.strip().lower(), matches)
        return matches

    def _search_by_dietary(self, node, dietary, matches):
        if node is None:
            return
        if node.recipe.dietary.strip().lower() == dietary:
            matches.append(node.recipe)
        self._search_by_dietary(node.left, dietary, matches)
        self._search_by_dietary(node.right, dietary, matches)

    def search_by_menu(self, menu: str) -> List[Recipe]:
        matches: List[Recipe] = []
        self._search_by_menu(self.root, menu.strip().lower(), matches)
        return matches

    def _search_by_menu(self, node, menu, matches):
        if node is None:
            return
        if node.recipe.menu.strip().lower() == menu:
            matches.append(node.recipe)
        self._search_by_menu(node.left, menu, matches)
        self._search_by_menu(node.right, menu, matches)

    def search_suggest(self, ingredient=None, menu=None, dietary=None) -> List[Recipe]:
        """Return recipes matching every criterion that was actually provided."""
        criteria = []
        if ingredient:
            criteria.append({r.name: r for r in self.search_by_ingredient(ingredient)})
        if menu:
            criteria.append({r.name: r for r in self.search_by_menu(menu)})
        if dietary:
            criteria.append({r.name: r for r in self.search_by_dietary(dietary)})

        if not criteria:
            return []

        common_names = set(criteria[0])
        for matches in criteria[1:]:
            common_names &= set(matches)
        return [criteria[0][name] for name in common_names]

    # -- traversal / favorites --------------------------------------------

    def in_order_traversal(self, node, recipes, favorites_only=False):
        """Left, root, right -> recipes come out sorted alphabetically by name."""
        if node:
            self.in_order_traversal(node.left, recipes, favorites_only)
            if not favorites_only or node.recipe.is_favorite:
                recipes.append(node.recipe)
            self.in_order_traversal(node.right, recipes, favorites_only)

    def get_all_recipes(self) -> List[Recipe]:
        recipes: List[Recipe] = []
        self.in_order_traversal(self.root, recipes)
        return recipes

    def get_favorite(self) -> List[Recipe]:
        favorites: List[Recipe] = []
        self.in_order_traversal(self.root, favorites, favorites_only=True)
        return favorites

    def mark_as_favorite(self, recipe: Recipe) -> None:
        if self.search_by_name(recipe.name):
            recipe.is_favorite = True

    def unmark_as_favorite(self, recipe: Recipe) -> None:
        if self.search_by_name(recipe.name):
            recipe.is_favorite = False
