"""The main hub: search bar, and buttons into the full/favorite lists, the
recipe suggester, and the add-recipe screen.
"""
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.relativelayout import RelativeLayout
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput

from ..state import tree
from ..theme import FONT_DISPLAY, PRIMARY_COLOR, SEARCH_FILTERS, TRANSPARENT
from ..widgets import CircularButton, show_popup

NO_FILTER_CHOSEN = "choose a search filtre"


class MainPageScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = RelativeLayout()
        layout.add_widget(Image(source="assets/images/background2.png",
                                 allow_stretch=True, keep_ratio=False))

        content = BoxLayout(orientation="vertical", padding=20, spacing=10,
                             size_hint=(1, 0.3), pos_hint={"top": 1})

        content.add_widget(Label(
            text="Welcome to TasteBite", font_size=30, color=PRIMARY_COLOR,
            size_hint=(1, 0.5), font_name=FONT_DISPLAY,
            pos_hint={"center_x": 0.5, "center_y": 0.5},
        ))

        self.search_box = TextInput(
            hint_text="Search recipes", font_size=20, size_hint=(None, None),
            size=(300, 40), multiline=False,
            pos_hint={"center_x": 0.5, "center_y": 0.5},
        )
        self.search_box.bind(on_text_validate=self.search)
        content.add_widget(self.search_box)

        self.filter_spinner = Spinner(
            text=NO_FILTER_CHOSEN, font_size=20, background_normal="",
            background_color=PRIMARY_COLOR, values=SEARCH_FILTERS,
            size_hint=(None, None), size=(300, 40),
            pos_hint={"center_x": 0.5, "center_y": 0.5}, font_name=FONT_DISPLAY,
        )
        content.add_widget(self.filter_spinner)

        all_button = Button(
            text="Alphabetically Ordered List", color=PRIMARY_COLOR, font_size=40,
            background_color=TRANSPARENT, background_normal="",
            size_hint=(None, None), size=(700, 100),
            pos_hint={"center_x": 0.5, "center_y": 0.55}, font_name=FONT_DISPLAY,
        )
        all_button.bind(on_release=self.get_all)
        layout.add_widget(all_button)

        favorite_button = Button(
            text="Favorite List", color=PRIMARY_COLOR, font_size=40,
            background_color=TRANSPARENT, background_normal="",
            size_hint=(None, None), size=(700, 100),
            pos_hint={"center_x": 0.5, "center_y": 0.35}, font_name=FONT_DISPLAY,
        )
        favorite_button.bind(on_release=self.get_favorite)
        layout.add_widget(favorite_button)

        suggest_button = Button(
            text="Suggest a Recipe", size_hint=(None, None), size=(250, 70),
            font_size=20, font_name=FONT_DISPLAY, background_normal="",
            background_color=PRIMARY_COLOR, pos_hint={"x": 0.05, "y": 0.05},
        )
        suggest_button.bind(on_release=self.go_to_suggest)
        layout.add_widget(suggest_button)

        add_button = CircularButton(text="+", font_size=50, color=(1, 1, 1, 1),
                                     pos_hint={"x": 0.85, "y": 0.05})
        add_button.bind(on_release=self.go_to_add)
        layout.add_widget(add_button)

        layout.add_widget(content)
        self.add_widget(layout)

    def search(self, *_args):
        term = self.search_box.text
        filter_type = self.filter_spinner.text

        if term == "":
            show_popup("Search Recipe", "Please enter text")
            return
        if filter_type == NO_FILTER_CHOSEN:
            show_popup("Search Recipe", "Please choose a search filter")
            return

        results = tree.search(filter_type, term)
        self.search_box.text = ""
        self.filter_spinner.text = NO_FILTER_CHOSEN
        self._show_results(results)

    def get_all(self, *_args):
        self._show_results(tree.get_all_recipes())

    def get_favorite(self, *_args):
        self._show_results(tree.get_favorite())

    def _show_results(self, recipes):
        list_screen = self.manager.get_screen("recipe_list")
        list_screen.display_recipes(recipes)
        self.manager.current = "recipe_list"

    def go_to_suggest(self, *_args):
        self.manager.current = "suggest_list"

    def go_to_add(self, *_args):
        self.manager.current = "add_list"
