# Лабораторная работа #5 — визуальное программирование (Tkinter)
import tkinter as tk


def task1():
    win = tk.Toplevel(root)
    win.title("Задание 1 - Поле и кнопка")
    entry = tk.Entry(win)
    entry.pack()

    def show_text():
        print(entry.get())

    btn = tk.Button(win, text="Вывести текст", command=show_text)
    btn.pack()


def task2():
    win = tk.Toplevel(root)
    win.title("Задание 2 - Listbox")
    listbox = tk.Listbox(win)
    for item in ["Яблоко", "Банан", "Апельсин"]:
        listbox.insert(tk.END, item)
    listbox.pack()

    def show_selection():
        try:
            selected = listbox.get(listbox.curselection())
            print(selected)
        except:
            print("Ничего не выбрано")

    btn = tk.Button(win, text="Показать выбранное", command=show_selection)
    btn.pack()


def task3():
    win = tk.Toplevel(root)
    win.title("Задание 3 - Меню")
    menubar = tk.Menu(win)
    file_menu = tk.Menu(menubar, tearoff=0)
    file_menu.add_command(label="Exit", command=win.destroy)
    menubar.add_cascade(label="File", menu=file_menu)
    win.config(menu=menubar)


def task4():
    win = tk.Toplevel(root)
    win.title("Задание 4 - Рисование")
    canvas = tk.Canvas(win, width=400, height=300, bg="white")
    canvas.pack()

    def draw(event):
        try:
            x, y = event.x, event.y
            canvas.create_oval(x - 5, y - 5, x + 5, y + 5, fill="blue")
        except:
            pass

    canvas.bind("<B1-Motion>", draw)


def task5():
    win = tk.Toplevel(root)
    win.title("Задание 5 - Конвертер")
    entry = tk.Entry(win)
    entry.pack()
    var = tk.StringVar(value="USD")
    radio_usd = tk.Radiobutton(win, text="USD", variable=var, value="USD")
    radio_usd.pack()
    radio_eur = tk.Radiobutton(win, text="EUR", variable=var, value="EUR")
    radio_eur.pack()

    def convert():
        try:
            rub = float(entry.get())
            if var.get() == "USD":
                result = rub / 90
            elif var.get() == "EUR":
                result = rub / 100
            label_result.config(text=f"Результат: {result:.2f}")
        except ValueError:
            label_result.config(text="Ошибка: введите число")
        except:
            label_result.config(text="Ошибка конвертации")

    btn = tk.Button(win, text="Конвертировать", command=convert)
    btn.pack()
    label_result = tk.Label(win, text="Результат:")
    label_result.pack()


root = tk.Tk()
root.title("Лабораторная работа #5")
tk.Label(root, text="Выберите задание:").pack(pady=10)
tk.Button(root, text="Задание 1 - Поле и кнопка", command=task1, width=30).pack(pady=2)
tk.Button(root, text="Задание 2 - Listbox", command=task2, width=30).pack(pady=2)
tk.Button(root, text="Задание 3 - Меню", command=task3, width=30).pack(pady=2)
tk.Button(root, text="Задание 4 - Рисование", command=task4, width=30).pack(pady=2)
tk.Button(root, text="Задание 5 - Конвертер", command=task5, width=30).pack(pady=2)
tk.Button(root, text="Выход", command=root.quit, width=30).pack(pady=10)
root.mainloop()