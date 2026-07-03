"""The landing screen: logo, tagline, and a button into the app."""
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.relativelayout import RelativeLayout

from ..state import load_recipes_from_disk
from ..theme import FONT_DISPLAY, LIGHT_COLOR, PRIMARY_COLOR


class WelcomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = RelativeLayout()
        layout.add_widget(Image(source="assets/images/background.png",
                                 allow_stretch=True, keep_ratio=False))

        content = BoxLayout(orientation="vertical", padding=20, spacing=10)
        content.add_widget(Image(source="assets/images/logo.png",
                                  allow_stretch=False, keep_ratio=False))
        content.add_widget(Label(
            text="Create your own recipe gallery",
            font_size=40,
            color=LIGHT_COLOR,
            halign="center",
            font_name=FONT_DISPLAY,
        ))

        start_button = Button(
            text="Get Started",
            font_size=30,
            size_hint=(None, None),
            size=(200, 70),
            pos_hint={"center_x": 0.5, "center_y": 0.5},
            color=PRIMARY_COLOR,
            background_normal="",
            background_color=LIGHT_COLOR,
            halign="center",
            font_name=FONT_DISPLAY,
        )
        start_button.bind(on_release=self.go_to_main)
        content.add_widget(start_button)

        layout.add_widget(content)
        self.add_widget(layout)

        # Load any previously saved recipes as soon as the app opens, so
        # they're ready to browse/search by the time the user reaches the
        # main screen.
        load_recipes_from_disk()

    def go_to_main(self, *_args):
        self.manager.current = "main_list"
