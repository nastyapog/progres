"""
Movie Library - Личная кинотека
Author: Кадырова Анастасия Руслановна
Version: 1.0.0
Description: GUI-приложение для хранения информации о фильмах
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE_NAME = "movies.json"


def load_movies():
    """Загрузка списка фильмов из JSON"""
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_movies(movies):
    """Сохранение списка фильмов в JSON"""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(movies, f, ensure_ascii=False, indent=4)


def add_movie():
    """Добавление фильма с валидацией"""
    title = entry_title.get().strip()
    genre = entry_genre.get().strip()
    year = entry_year.get().strip()
    rating = entry_rating.get().strip()

    # Проверка на пустые поля
    if not title or not genre or not year or not rating:
        messagebox.showwarning("Ошибка", "Заполните все поля!")
        return

    # Валидация года
    if not year.isdigit():
        messagebox.showwarning("Ошибка", "Год должен быть числом!")
        return

    year_int = int(year)
    if year_int < 1888 or year_int > 2026:
        messagebox.showwarning("Ошибка", "Год должен быть от 1888 до 2026!")
        return

    # Валидация рейтинга
    try:
        rating_float = float(rating)
        if rating_float < 0 or rating_float > 10:
            messagebox.showwarning("Ошибка", "Рейтинг должен быть от 0 до 10!")
            return
    except ValueError:
        messagebox.showwarning("Ошибка", "Рейтинг должен быть числом!")
        return

    movies = load_movies()
    movies.append({
        "title": title,
        "genre": genre,
        "year": year_int,
        "rating": rating_float
    })
    save_movies(movies)

    # Очищаем поля ввода
    entry_title.delete(0, tk.END)
    entry_genre.delete(0, tk.END)
    entry_year.delete(0, tk.END)
    entry_rating.delete(0, tk.END)

    update_table()
    messagebox.showinfo("Успех", f"Фильм «{title}» добавлен!")


def update_table(movies=None):
    """Обновление таблицы"""
    for row in tree.get_children():
        tree.delete(row)

    if movies is None:
        movies = load_movies()

    for movie in movies:
        tree.insert("", tk.END, values=(
            movie["title"],
            movie["genre"],
            movie["year"],
            f"{movie['rating']:.1f}"
        ))


def apply_filter():
    """Фильтрация по жанру и году"""
    genre_filter = entry_filter_genre.get().strip().lower()
    year_filter = entry_filter_year.get().strip()

    movies = load_movies()
    filtered = movies

    if genre_filter:
        filtered = [m for m in filtered if genre_filter in m["genre"].lower()]

    if year_filter:
        if year_filter.isdigit():
            filtered = [m for m in filtered if m["year"] == int(year_filter)]
        else:
            messagebox.showwarning("Ошибка", "Год фильтрации должен быть числом!")

    update_table(filtered)


def reset_filter():
    """Сброс фильтров и показ всех фильмов"""
    entry_filter_genre.delete(0, tk.END)
    entry_filter_year.delete(0, tk.END)
    update_table()


def delete_selected():
    """Удаление выбранного фильма"""
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Ошибка", "Выберите фильм для удаления!")
        return

    # Получаем название фильма для подтверждения
    values = tree.item(selected[0])["values"]
    title = values[0]

    if messagebox.askyesno("Подтверждение", f"Удалить фильм «{title}»?"):
        movies = load_movies()
        # Удаляем по названию (в реальном проекте лучше по ID)
        movies = [m for m in movies if m["title"] != title]
        save_movies(movies)
        update_table()
        messagebox.showinfo("Успех", f"Фильм «{title}» удалён!")


# ========== СОЗДАНИЕ ИНТЕРФЕЙСА ==========

window = tk.Tk()
window.title("Movie Library - Личная кинотека")
window.geometry("850x550")
window.resizable(True, True)
window.config(bg="#f0f0f0")
# ===== Верхний фрейм (добавление фильма) =====
input_frame = tk.LabelFrame(window, text="Добавление фильма", bg="#f0f0f0", font=("Arial", 10, "bold"), padx=10, pady=10)
input_frame.pack(side="top", fill="x", padx=10, pady=10)

# Название
tk.Label(input_frame, text="Название:", bg="#f0f0f0", font=("Arial", 10)).grid(row=0, column=0, sticky="w", padx=5, pady=5)
entry_title = tk.Entry(input_frame, width=25, font=("Arial", 10))
entry_title.grid(row=0, column=1, padx=5, pady=5)

# Жанр
tk.Label(input_frame, text="Жанр:", bg="#f0f0f0", font=("Arial", 10)).grid(row=0, column=2, sticky="w", padx=5, pady=5)
entry_genre = tk.Entry(input_frame, width=20, font=("Arial", 10))
entry_genre.grid(row=0, column=3, padx=5, pady=5)

# Год
tk.Label(input_frame, text="Год:", bg="#f0f0f0", font=("Arial", 10)).grid(row=0, column=4, sticky="w", padx=5, pady=5)
entry_year = tk.Entry(input_frame, width=10, font=("Arial", 10))
entry_year.grid(row=0, column=5, padx=5, pady=5)

# Рейтинг
tk.Label(input_frame, text="Рейтинг (0-10):", bg="#f0f0f0", font=("Arial", 10)).grid(row=0, column=6, sticky="w", padx=5, pady=5)
entry_rating = tk.Entry(input_frame, width=8, font=("Arial", 10))
entry_rating.grid(row=0, column=7, padx=5, pady=5)

# Кнопка "Добавить фильм"
btn_add = tk.Button(input_frame, text="➕ Добавить фильм", command=add_movie, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), padx=10)
btn_add.grid(row=0, column=8, padx=10, pady=5)

# ===== Фрейм для фильтров =====
filter_frame = tk.LabelFrame(window, text="Фильтрация", bg="#f0f0f0", font=("Arial", 10, "bold"), padx=10, pady=10)
filter_frame.pack(pady=5, padx=10, fill="x")

tk.Label(filter_frame, text="Жанр:", bg="#f0f0f0", font=("Arial", 10)).grid(row=0, column=0, padx=5)
entry_filter_genre = tk.Entry(filter_frame, width=20, font=("Arial", 10))
entry_filter_genre.grid(row=0, column=1, padx=5)

tk.Label(filter_frame, text="Год:", bg="#f0f0f0", font=("Arial", 10)).grid(row=0, column=2, padx=5)
entry_filter_year = tk.Entry(filter_frame, width=10, font=("Arial", 10))
entry_filter_year.grid(row=0, column=3, padx=5)

btn_filter = tk.Button(filter_frame, text="🔍 Применить", command=apply_filter, bg="#2196F3", fg="white", font=("Arial", 10))
btn_filter.grid(row=0, column=4, padx=5)

btn_reset = tk.Button(filter_frame, text="🗑 Сбросить", command=reset_filter, bg="#FF9800", fg="white", font=("Arial", 10))
btn_reset.grid(row=0, column=5, padx=5)

btn_delete = tk.Button(filter_frame, text="❌ Удалить выбранный", command=delete_selected, bg="#f44336", fg="white", font=("Arial", 10))
btn_delete.grid(row=0, column=6, padx=5)

# ===== Таблица (Treeview) =====
columns = ("Название", "Жанр", "Год", "Рейтинг")
tree = ttk.Treeview(window, columns=columns, show="headings", height=15)

# Настройка заголовков
tree.heading("Название", text="Название фильма")
tree.heading("Жанр", text="Жанр")
tree.heading("Год", text="Год выпуска")
tree.heading("Рейтинг", text="Рейтинг (0-10)")

# Настройка ширины колонок
tree.column("Название", width=250)
tree.column("Жанр", width=150)
tree.column("Год", width=100)
tree.column("Рейтинг", width=100)

# Скроллбар
scrollbar = ttk.Scrollbar(window, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side=tk.LEFT, pady=10, padx=(10, 0), fill="both", expand=True)
scrollbar.pack(side=tk.RIGHT, pady=10, padx=(0, 10), fill="y")

# Статусная строка
status_var = tk.StringVar(value="Готов к работе. Добавьте свой первый фильм!")
status_bar = tk.Label(window, textvariable=status_var, bd=1, relief=tk.SUNKEN, anchor=tk.W, bg="#f0f0f0", font=("Arial", 9))
status_bar.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=5)

# Инициализация файла, если его нет
if not os.path.exists(FILE_NAME):
    save_movies([])

# Заполняем таблицу данными из JSON
update_table()
status_var.set(f"Загружено {len(load_movies())} фильмов")

# Запуск приложения
window.mainloop()