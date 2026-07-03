"""Small reusable widgets shared across screens."""
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.graphics import Color, Ellipse

from .theme import PRIMARY_COLOR, TRANSPARENT


class CircularButton(Button):
    """A round button, used for the '+' add-recipe action."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (None, None)
        self.size = (80, 80)
        self.background_color = TRANSPARENT

        with self.canvas.before:
            Color(*PRIMARY_COLOR)
            self._circle = Ellipse(size=self.size, pos=self.pos)

        self.bind(pos=self._update_circle, size=self._update_circle)

    def _update_circle(self, *_args):
        self._circle.pos = self.pos
        self._circle.size = self.size


def show_popup(title: str, message: str) -> None:
    """Show a small dismissible popup. Used for validation errors and confirmations."""
    Popup(
        title=title,
        content=Label(text=message),
        size_hint=(None, None),
        size=(400, 200),
    ).open()
