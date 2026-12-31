from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.core.window import Window
from kivy.clock import Clock
import os

PASSWORD = "676711"

class AnonymousLocker(App):
    def build(self):
        Window.fullscreen = True
        Window.clearcolor = (0, 0, 0, 1)
        Window.bind(on_keyboard=self.on_key)

        self.entered = ""
        root = BoxLayout(orientation="vertical", padding=15, spacing=10)

        # Верхний заголовок
        root.add_widget(Label(
            text="WE ARE ANONYMOUS",
            font_size="22sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=40
        ))

        # Картинка маски (если файл mask.png лежит рядом с main.py)
        if os.path.exists("mask.png"):
            root.add_widget(Image(
                source="mask.png",
                allow_stretch=True,
                keep_ratio=True,
                size_hint_y=0.35
            ))
        elif os.path.exists("mask.jpg"):
            root.add_widget(Image(
                source="mask.jpg",
                allow_stretch=True,
                keep_ratio=True,
                size_hint_y=0.35
            ))
        else:
            # Если картинки нет — просто пустое место
            root.add_widget(Label(text="", size_hint_y=0.35))

        # Надпись по центру
        root.add_widget(Label(
            text="hacked by anonymous",
            font_size="20sp",
            color=(0, 1, 0, 1),
            size_hint_y=None,
            height=40
        ))

        # Поле ввода (видно цифры)
        self.display = Label(
            text="",
            font_size="28sp",
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=50
        )
        root.add_widget(self.display)

        # Кнопки
        grid = GridLayout(cols=3, spacing=8, size_hint_y=0.45)
        keys = ["1","2","3","4","5","6","7","8","9","⌫","0","РАЗБЛОК"]

        for key in keys:
            btn = Button(
                text=key,
                font_size="22sp",
                background_normal="",
                background_color=(0.15, 0.15, 0.15, 1),
                color=(0, 1, 0, 1),
                on_press=self.on_press
            )
            grid.add_widget(btn)

        root.add_widget(grid)

        self.status = Label(text="", font_size="16sp", size_hint_y=None, height=30)
        root.add_widget(self.status)

        return root

    def on_key(self, window, key, *args):
        if key == 27:  # "Назад"
            return True
        return False

    def on_press(self, instance):
        key = instance.text

        if key == "⌫":
            self.entered = self.entered[:-1]
        elif key == "РАЗБЛОК":
            if self.entered == PASSWORD:
                self.status.text = "✅ ДОСТУП РАЗРЕШЁН"
                Window.unbind(on_keyboard=self.on_key)
                Clock.schedule_once(lambda dt: self.stop(), 1)
            else:
                self.status.text = "❌ НЕВЕРНЫЙ ПАРОЛЬ"
                self.entered = ""
        else:
            if len(self.entered) < 20:
                self.entered += key

        self.display.text = self.entered

if __name__ == "__main__":
    AnonymousLocker().run()
