
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class CalculatorApp(App):

    def build(self):
        self.expression = ""

        main = BoxLayout(
            orientation="vertical",
            padding=10,
            spacing=10
        )

        self.display = Label(
            text="0",
            font_size=40,
            size_hint=(1, 0.25)
        )

        main.add_widget(self.display)

        grid = GridLayout(cols=4, spacing=8)

        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "C", "0", "=", "+"
        ]

        for value in buttons:
            btn = Button(text=value, font_size=28)
            btn.bind(on_press=self.calculate)
            grid.add_widget(btn)

        main.add_widget(grid)
        return main

    def calculate(self, instance):
        value = instance.text

        if value == "C":
            self.expression = ""

        elif value == "=":
            try:
                allowed = set("0123456789+-*/.() ")
                if not self.expression or not set(self.expression) <= allowed:
                    raise ValueError()

                self.expression = str(
                    eval(self.expression, {"__builtins__": {}})
                )

            except Exception:
                self.expression = "Error"

        else:
            if self.expression == "Error":
                self.expression = ""
            self.expression += value

        self.display.text = self.expression or "0"


CalculatorApp().run()
      
