import tkinter as tk

isClicked = False

# Логіка базових кнопок
def btn_click(x):
    global isClicked

    operators = ['/', 'x', '-', '+', '^']

    if isClicked:
        if x not in operators:
            entry.delete(0, tk.END)
        isClicked = False

    text = entry.get()
    if x == 'x':
        entry.insert(len(text), '*')
        return
    elif x == '^':
        entry.insert(len(text), '**')
        return

    entry.insert(len(text), x)


# Логіка кнопки очищення
def btn_clear():
    entry.delete(0, tk.END)


# Логіка кнопки '='
def btn_equal():
    global isClicked
    try:
        expr = entry.get()
        if not expr: return

        isClicked = True
        result = round(eval(expr), 10)
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except ZeroDivisionError:
        entry.delete(0, tk.END)
        entry.insert(0, "Не можна ділити на 0")
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Помилка")


# Логіка кнопки '←'
def btn_delete():
    text = entry.get()
    if text:
        entry.delete(len(text) - 1, tk.END)


# Логіка кнопки 'bin'
def btn_binary():
    global isClicked
    try:
        num = int(float(entry.get()))
        entry.delete(0, tk.END)
        entry.insert(0, bin(num)[2:])
        isClicked = True
    except (ValueError, Exception):
        entry.delete(0, tk.END)
        entry.insert(0, "Не ціле число")


# Створення кнопок
def create_buttons(buttons, row, col):
    for btn in buttons:
        if btn == "C":
            action = btn_clear
        elif btn == "=":
            action = btn_equal
        elif btn == "←":
            action = btn_delete
        elif btn == "bin":
            action = btn_binary
        else:
            action = lambda x=btn: btn_click(x)

        b = tk.Button(root, text=btn, width=3, height=1, font=(text_type, text_size), command=action)
        b.grid(row=row, column=col, padx=1, pady=1)

        col += 1
        if col > 3:
            row += 1
            col = 0


# Ініціалізація вікна
root = tk.Tk()
root.title("Калькулятор")
root.resizable(width=False, height=False)

# Шрифт та розмір тексту
text_type = "Consolas"
text_size = 19

entry = tk.Entry(root, width=14, font=(text_type, text_size), bd=5, justify="right")
entry.grid(row=0, column=0, columnspan=4)

buttons = [
    'C', '^', 'bin', '←',
    '7', '8', '9', '/',
    '4', '5', '6', 'x',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row = 1
col = 0

create_buttons(buttons, row, col)

root.mainloop()