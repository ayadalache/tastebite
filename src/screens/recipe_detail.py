"""Shows a single recipe, with the ability to favorite, edit, save or delete it."""
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.relativelayout import RelativeLayout

from ..models import Recipe
from ..state import persist, tree
from ..theme import FONT_DISPLAY, PRIMARY_COLOR, TRANSPARENT
from ..widgets import show_popup


def _action_button(text):
    return Button(text=text, background_normal="", background_color=PRIMARY_COLOR,
                  color=(1, 1, 1, 1), font_name=FONT_DISPLAY, font_size=30,
                  size_hint=(None, None), size=(300, 60))


class RecipeDetailScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = RelativeLayout()
        layout.add_widget(Image(source="assets/images/background2.png",
                                 allow_stretch=True, keep_ratio=False))
        self.content = BoxLayout(orientation="vertical", padding=5, spacing=0,
                                  size_hint=(1, None), pos_hint={"top": 0.8})
        layout.add_widget(self.content)
        self.add_widget(layout)

    def display_recipe(self, recipe: Recipe):
        self.content.clear_widgets()
        self._recipe = recipe

        head = BoxLayout(orientation="vertical", padding=20, spacing=10,
                          size_hint=(1, None), height=100, pos_hint={"top": 1})
        head.add_widget(Label(text=recipe.name, font_size=40, size_hint=(1, 0.1),
                               color=PRIMARY_COLOR, font_name=FONT_DISPLAY))
        back_button = Button(text="<", font_size=40, background_color=TRANSPARENT,
                              size_hint=(0.1, 0.1), color=PRIMARY_COLOR)
        back_button.bind(on_release=self.go_to_main)
        head.add_widget(back_button)
        self.content.add_widget(head)

        info_layout = GridLayout(cols=2, spacing=5, size_hint=(None, None), size=(600, 100),
                                  pos_hint={"center_x": 0.5, "center_y": 0.5})

        info_layout.add_widget(Label(text="Ingredients:", font_size=30, font_name=FONT_DISPLAY,
                                      color=PRIMARY_COLOR, size_hint=(None, None), size=(250, 100)))
        self.ingredients_input = self._readonly_text("\n".join(recipe.ingredients))
        info_layout.add_widget(self.ingredients_input)

        info_layout.add_widget(Label(text="Instructions:", font_size=30, font_name=FONT_DISPLAY,
                                      color=PRIMARY_COLOR, size_hint=(None, None), size=(250, 100)))
        self.instructions_input = self._readonly_text(recipe.instructions)
        info_layout.add_widget(self.instructions_input)

        info_layout.add_widget(Label(text="Dietary type:", font_size=30, font_name=FONT_DISPLAY,
                                      color=PRIMARY_COLOR, size_hint=(None, None), size=(250, 50)))
        self.dietary_value = self._readonly_text(recipe.dietary, height=50)
        info_layout.add_widget(self.dietary_value)

        info_layout.add_widget(Label(text="Menu type:", font_size=30, font_name=FONT_DISPLAY,
                                      color=PRIMARY_COLOR, size_hint=(None, None), size=(250, 50)))
        self.menu_value = self._readonly_text(recipe.menu, height=50)
        info_layout.add_widget(self.menu_value)

        self.favorite_button = _action_button("Unfavorite" if recipe.is_favorite else "Favorite")
        self.favorite_button.bind(on_release=lambda _btn: self.toggle_favorite())
        info_layout.add_widget(self.favorite_button)

        edit_button = _action_button("Edit")
        edit_button.bind(on_release=self.toggle_edit)
        info_layout.add_widget(edit_button)

        delete_button = _action_button("Delete")
        delete_button.bind(on_release=lambda _btn: self.delete())
        info_layout.add_widget(delete_button)

        save_button = _action_button("Save")
        save_button.bind(on_release=lambda _btn: self.save())
        info_layout.add_widget(save_button)

        self.content.add_widget(info_layout)

    @staticmethod
    def _readonly_text(text, height=100):
        from kivy.uix.textinput import TextInput
        return TextInput(text=text, font_size=20, font_name=FONT_DISPLAY,
                          size_hint=(None, None), size=(350, height),
                          multiline=True, readonly=True)

    def toggle_edit(self, *_args):
        for field in (self.ingredients_input, self.instructions_input,
                      self.menu_value, self.dietary_value):
            field.readonly = not field.readonly

    def toggle_favorite(self):
        if self._recipe.is_favorite:
            tree.unmark_as_favorite(self._recipe)
            self.favorite_button.text = "Favorite"
            show_popup("Recipe", "Recipe removed from favorites")
        else:
            tree.mark_as_favorite(self._recipe)
            self.favorite_button.text = "Unfavorite"
            show_popup("Recipe", "Recipe added to favorites")
        persist()

    def delete(self):
        tree.delete(self._recipe)
        persist()
        show_popup("Recipe", "Recipe deleted successfully")
        self.go_to_main()

    def save(self):
        menu = self.menu_value.text.strip()
        dietary = self.dietary_value.text.strip()
        ingredients = [line for line in self.ingredients_input.text.strip().split("\n") if line]
        instructions = self.instructions_input.text.strip()

        if not menu:
            show_popup("Add Recipe", "Please select a menu type")
            return
        if not dietary:
            show_popup("Add Recipe", "Please add a dietary type")
            return
        if not ingredients:
            show_popup("Add Recipe", "Please enter the ingredients")
            return
        if not instructions:
            show_popup("Add Recipe", "Please enter the instructions")
            return

        tree.delete(self._recipe)
        updated = Recipe(
            name=self._recipe.name,
            menu=menu,
            dietary=dietary,
            ingredients=ingredients,
            instructions=instructions,
            is_favorite=self._recipe.is_favorite,
        )
        tree.insert(updated)
        persist()
        self._recipe = updated
        show_popup("Add Recipe", "Recipe edited successfully")

    def go_to_main(self, *_args):
        self.manager.current = "main_list"
