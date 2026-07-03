"""Displays a list of recipes (search results, all recipes, or favorites)
as tappable buttons leading to the detail screen.
"""
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.relativelayout import RelativeLayout
from kivy.uix.scrollview import ScrollView

from ..theme import FONT_DISPLAY, PRIMARY_COLOR, TRANSPARENT


class RecipeListScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = RelativeLayout()
        layout.add_widget(Image(source="assets/images/background2.png",
                                 allow_stretch=True, keep_ratio=False))

        head = BoxLayout(orientation="vertical", padding=20, spacing=10,
                          size_hint=(1, None), height=150, pos_hint={"top": 1})
        head.add_widget(Label(text="Recipes", font_size=40, size_hint=(1, 0.1),
                               color=PRIMARY_COLOR, font_name=FONT_DISPLAY))
        back_button = Button(text="<", font_size=40, background_color=TRANSPARENT,
                              size_hint=(0.1, 0.1), color=PRIMARY_COLOR)
        back_button.bind(on_release=self.go_to_main)
        head.add_widget(back_button)
        layout.add_widget(head)

        scroll_view = ScrollView(size_hint=(1, None), size=(1000, 800),
                                  pos_hint={"top": 0.75})
        self.content = GridLayout(cols=3, spacing=5, padding=20,
                                   size_hint=(1, None), pos_hint={"center_x": 0.5})
        self.content.bind(minimum_height=self.content.setter("height"))
        scroll_view.add_widget(self.content)
        layout.add_widget(scroll_view)

        self.add_widget(layout)

    def display_recipes(self, recipes):
        self.content.clear_widgets()

        if not recipes:
            self.content.add_widget(Label(
                text="No recipes found", font_size=40, size_hint=(1, 0.1),
                color=PRIMARY_COLOR, font_name=FONT_DISPLAY,
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ))
            return

        for recipe in recipes:
            dish_button = Button(
                text=recipe.name, background_normal="", background_color=PRIMARY_COLOR,
                color=(1, 1, 1, 1), font_name=FONT_DISPLAY, font_size=20,
                size_hint=(None, None), size=(250, 60),
            )
            dish_button.bind(on_release=lambda _btn, recipe=recipe: self.go_to_detail(recipe))
            self.content.add_widget(dish_button)

    def go_to_main(self, *_args):
        self.manager.current = "main_list"

    def go_to_detail(self, recipe):
        detail_screen = self.manager.get_screen("detail_list")
        detail_screen.display_recipe(recipe)
        self.manager.current = "detail_list"
