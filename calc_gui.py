import tkinter as tk
from math_logic import CalculatorEngine


class CalculatorGUI:
    def __init__(self):
        self.engine = CalculatorEngine()

        self.root = tk.Tk()
        self.root.title("Számológép")
        self.root.geometry("340x400")
        self.root.resizable(True, True)

        self.expression = ""

        self.display = tk.Entry(self.root, font=("Arial", 20), bd=10, relief=tk.RIDGE, justify='right')
        self.display.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=15)

        self.create_buttons()

    def create_buttons(self):
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
            ('=', 5, 0)
        ]

        for (text, row, col) in buttons:
            if text == '=':
                btn = tk.Button(self.root, text=text, width=32, height=2,
                                command=self.calculate)
                btn.grid(row=row, column=col, columnspan=4)
            else:
                btn = tk.Button(self.root, text=text, width=8, height=2,
                                command=lambda t=text: self.on_click(t))
                btn.grid(row=row, column=col)

    def on_click(self, char):
        if char == 'C':
            self.expression = ""
        else:
            self.expression += str(char)

        self.update_display()

    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)

    def calculate(self):
        try:
            result = self.engine.evaluate(self.expression)
            self.expression = str(result)
        except ValueError as e:
            self.expression = "Hiba"

        self.update_display()

    def run(self):
        self.root.mainloop()

