"""Form for adding a brand new recipe."""
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.relativelayout import RelativeLayout
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput

from ..models import Recipe
from ..state import persist, tree
from ..theme import DIETARY_CATEGORIES, FONT_DISPLAY, MENU_CATEGORIES, PRIMARY_COLOR, TRANSPARENT
from ..widgets import show_popup

NOT_SELECTED = "Select"


def _field_row(grid, label_text, widget):
    grid.add_widget(Label(text=label_text, font_size=30, size_hint_y=None, height=50,
                           color=PRIMARY_COLOR, font_name=FONT_DISPLAY))
    grid.add_widget(widget)


class AddPageScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = RelativeLayout()
        layout.add_widget(Image(source="assets/images/background2.png",
                                 allow_stretch=True, keep_ratio=False))

        content = BoxLayout(orientation="vertical", padding=20, spacing=10)

        content.add_widget(Label(text="Add a Recipe", font_size=40, size_hint=(1, 0.1),
                                  color=PRIMARY_COLOR, font_name=FONT_DISPLAY))

        back_button = Button(text="<", font_size=40, background_color=TRANSPARENT,
                              size_hint=(0.1, 0.1), color=PRIMARY_COLOR,
                              pos_hint={"top": 1, "y": 0})
        back_button.bind(on_release=self.go_to_main)
        content.add_widget(back_button)

        categories_grid = GridLayout(cols=2, spacing=10, size_hint_y=None)
        self.menu_spinner = Spinner(text=NOT_SELECTED, font_size=30, background_normal="",
                                     background_color=PRIMARY_COLOR, values=MENU_CATEGORIES,
                                     size_hint_y=None, height=50, font_name=FONT_DISPLAY)
        self.dietary_spinner = Spinner(text=NOT_SELECTED, font_size=30, background_normal="",
                                        background_color=PRIMARY_COLOR, values=DIETARY_CATEGORIES,
                                        size_hint_y=None, height=50, font_name=FONT_DISPLAY)
        _field_row(categories_grid, "Menu category:", self.menu_spinner)
        _field_row(categories_grid, "Dietary category:", self.dietary_spinner)
        content.add_widget(categories_grid)

        name_grid = GridLayout(cols=2, spacing=10, size_hint_y=None)
        self.name_input = TextInput(hint_text="Enter the name", font_size=20,
                                     size_hint_y=None, height=40, multiline=False)
        _field_row(name_grid, "Name:", self.name_input)
        content.add_widget(name_grid)

        ingredient_grid = GridLayout(cols=2, spacing=10, size_hint_y=None)
        self.ingredient_input = TextInput(hint_text="One ingredient per line",
                                           size_hint_y=None, height=100, font_size=20,
                                           multiline=True)
        _field_row(ingredient_grid, "Ingredients:", self.ingredient_input)
        content.add_widget(ingredient_grid)

        instruction_grid = GridLayout(cols=2, spacing=10, size_hint_y=None)
        self.instruction_input = TextInput(hint_text="Enter the instructions",
                                            size_hint_y=None, height=100, font_size=20,
                                            multiline=True)
        _field_row(instruction_grid, "Instructions:", self.instruction_input)
        content.add_widget(instruction_grid)

        add_button = Button(text="Add", background_normal="",
                             pos_hint={"center_x": 0.5, "center_y": 0.5},
                             background_color=PRIMARY_COLOR, color=(1, 1, 1, 1),
                             font_name=FONT_DISPLAY, font_size=20,
                             size_hint=(None, None), size=(200, 60))
        add_button.bind(on_release=self.add)
        content.add_widget(add_button)

        layout.add_widget(content)
        self.add_widget(layout)

    def add(self, *_args):
        name = self.name_input.text.strip()
        menu = self.menu_spinner.text
        dietary = self.dietary_spinner.text
        ingredients_text = self.ingredient_input.text.strip()
        instructions = self.instruction_input.text.strip()

        if dietary == NOT_SELECTED:
            show_popup("Add Recipe", "Please select a dietary category")
            return
        if menu == NOT_SELECTED:
            show_popup("Add Recipe", "Please select a menu category")
            return
        if not name:
            show_popup("Add Recipe", "Please enter a name")
            return
        if not ingredients_text:
            show_popup("Add Recipe", "Please enter the ingredients")
            return
        if not instructions:
            show_popup("Add Recipe", "Please enter the instructions")
            return

        # NOTE: the original code called Recipe(name, dietary, menu, ...),
        # but Recipe's fields are (name, menu, dietary, ...) - every recipe
        # added through the app had its menu/dietary swapped. Fixed here.
        recipe = Recipe(
            name=name,
            menu=menu,
            dietary=dietary,
            ingredients=ingredients_text.split("\n"),
            instructions=instructions,
        )
        tree.insert(recipe)
        persist()
        show_popup("Add Recipe", "Recipe added successfully")
        self._reset_fields()

    def go_to_main(self, *_args):
        self._reset_fields()
        self.manager.current = "main_list"

    def _reset_fields(self):
        self.name_input.text = ""
        self.dietary_spinner.text = NOT_SELECTED
        self.menu_spinner.text = NOT_SELECTED
        self.ingredient_input.text = ""
        self.instruction_input.text = ""
