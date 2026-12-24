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

