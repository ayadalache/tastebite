"""The Kivy App: wires up all screens into a ScreenManager."""
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, SlideTransition

from .screens import (
    AddPageScreen,
    MainPageScreen,
    RecipeDetailScreen,
    RecipeListScreen,
    SuggestPageScreen,
    WelcomeScreen,
)


class TasteBiteApp(App):
    title = "TasteBite"

    def build(self):
        sm = ScreenManager(transition=SlideTransition())
        sm.add_widget(WelcomeScreen(name="welcome"))
        sm.add_widget(MainPageScreen(name="main_list"))
        sm.add_widget(AddPageScreen(name="add_list"))
        sm.add_widget(SuggestPageScreen(name="suggest_list"))
        sm.add_widget(RecipeListScreen(name="recipe_list"))
        sm.add_widget(RecipeDetailScreen(name="detail_list"))
        return sm
