"""
Simple Calculator App
A basic calculator built with Tkinter (Python standard library).
"""

import tkinter as tk


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("320x420")
        self.root.resizable(False, False)

        self.expression = ""
        self.display_var = tk.StringVar()

        display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Arial", 24),
            bd=10,
            insertwidth=2,
            justify="right",
        )
        display.pack(fill=tk.BOTH, padx=10, pady=10, ipady=10)

        buttons = [
            ("7", "8", "9", "/"),
            ("4", "5", "6", "*"),
            ("1", "2", "3", "-"),
            ("0", ".", "=", "+"),
        ]

        btn_frame = tk.Frame(root)
        btn_frame.pack(expand=True, fill="both")

        for row in buttons:
            row_frame = tk.Frame(btn_frame)
            row_frame.pack(expand=True, fill="both")
            for symbol in row:
                tk.Button(
                    row_frame,
                    text=symbol,
                    font=("Arial", 16),
                    width=4,
                    height=2,
                    command=lambda s=symbol: self.on_button_click(s),
                ).pack(side=tk.LEFT, expand=True, fill="both")

        tk.Button(root, text="Clear", font=("Arial", 14), command=self.clear).pack(
            fill=tk.BOTH, padx=10, pady=5
        )

    def on_button_click(self, symbol):
        if symbol == "=":
            self.calculate()
        else:
            self.expression += symbol
            self.display_var.set(self.expression)

    def calculate(self):
        try:
            # Restrict eval to basic arithmetic only (no builtins/names allowed)
            result = eval(self.expression, {"__builtins__": None}, {})
            self.display_var.set(str(result))
            self.expression = str(result)
        except Exception:
            self.display_var.set("Error")
            self.expression = ""

    def clear(self):
        self.expression = ""
        self.display_var.set("")


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
