"""Lets the user get recipe suggestions from an ingredient and/or category."""
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.relativelayout import RelativeLayout
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput

from ..state import tree
from ..theme import DIETARY_CATEGORIES, FONT_DISPLAY, MENU_CATEGORIES, PRIMARY_COLOR, TRANSPARENT
from ..widgets import show_popup

NOT_SELECTED = "Select"


class SuggestPageScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = RelativeLayout()
        layout.add_widget(Image(source="assets/images/background2.png",
                                 allow_stretch=True, keep_ratio=False))

        content = BoxLayout(orientation="vertical", padding=20, spacing=10)

        content.add_widget(Label(text="Suggest a Recipe for me", font_size=40,
                                  size_hint=(1, 0.1), color=PRIMARY_COLOR,
                                  font_name=FONT_DISPLAY))

        back_button = Button(text="<", font_size=40, background_color=TRANSPARENT,
                              size_hint=(0.1, 0.1), color=PRIMARY_COLOR,
                              pos_hint={"top": 1, "y": 0})
        back_button.bind(on_release=self.go_to_main)
        content.add_widget(back_button)

        content.add_widget(Label(text="Ingredient:", size_hint=(1, 0.1), font_size=30,
                                  color=PRIMARY_COLOR, font_name=FONT_DISPLAY))
        self.ingredient_input = TextInput(
            hint_text="Enter an ingredient that you have at home",
            size_hint=(None, None), size=(600, 100), font_size=30,
            multiline=True, pos_hint={"center_x": 0.5, "center_y": 0.5},
        )
        content.add_widget(self.ingredient_input)

        content.add_widget(Label(text="Dietary category:", font_size=30, size_hint=(1, 0.1),
                                  color=PRIMARY_COLOR, font_name=FONT_DISPLAY))
        self.dietary_spinner = Spinner(
            text=NOT_SELECTED, font_size=30, background_normal="",
            background_color=PRIMARY_COLOR, values=DIETARY_CATEGORIES,
            size_hint=(None, None), size=(200, 50),
            pos_hint={"center_x": 0.5, "center_y": 0.5}, font_name=FONT_DISPLAY,
        )
        content.add_widget(self.dietary_spinner)

        content.add_widget(Label(text="Menu category:", font_size=30, color=PRIMARY_COLOR,
                                  font_name=FONT_DISPLAY, size_hint=(1, 0.1)))
        self.menu_spinner = Spinner(
            text=NOT_SELECTED, font_size=30, background_normal="",
            background_color=PRIMARY_COLOR, values=MENU_CATEGORIES,
            size_hint=(None, None), pos_hint={"center_x": 0.5, "center_y": 0.5},
            size=(200, 50), font_name=FONT_DISPLAY,
        )
        content.add_widget(self.menu_spinner)

        suggest_button = Button(
            text="Suggest", background_normal="", pos_hint={"center_x": 0.5, "center_y": 0.5},
            background_color=PRIMARY_COLOR, color=(1, 1, 1, 1), font_name=FONT_DISPLAY,
            font_size=20, size_hint=(None, None), size=(200, 60),
        )
        suggest_button.bind(on_release=self.suggest)
        content.add_widget(suggest_button)

        layout.add_widget(content)
        self.add_widget(layout)

    def suggest(self, *_args):
        menu = self.menu_spinner.text
        dietary = self.dietary_spinner.text
        ingredients = self.ingredient_input.text.strip()

        if not ingredients and menu == NOT_SELECTED and dietary == NOT_SELECTED:
            show_popup("Suggest Recipe",
                       "Please enter an ingredient, or choose a menu \nor dietary category")
            return

        results = tree.search_suggest(
            ingredient=ingredients or None,
            menu=None if menu == NOT_SELECTED else menu,
            dietary=None if dietary == NOT_SELECTED else dietary,
        )

        list_screen = self.manager.get_screen("recipe_list")
        list_screen.display_recipes(results)
        self.manager.current = "recipe_list"
        self._reset_fields()

    def go_to_main(self, *_args):
        self._reset_fields()
        self.manager.current = "main_list"

    def _reset_fields(self):
        self.menu_spinner.text = NOT_SELECTED
        self.dietary_spinner.text = NOT_SELECTED
        self.ingredient_input.text = ""
