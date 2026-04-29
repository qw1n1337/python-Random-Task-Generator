import tkinter as tk
from tkinter import messagebox, ttk
import random
import json
import os
from datetime import datetime

class RandomTaskGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        # Предопределённые задачи
        self.default_tasks = [
            {"name": "Прочитать статью по Python", "type": "учёба"},
            {"name": "Сделать зарядку 15 минут", "type": "спорт"},
            {"name": "Написать отчёт для работы", "type": "работа"},
            {"name": "Посмотреть лекцию по алгоритмам", "type": "учёба"},
            {"name": "Пробежка 3 км", "type": "спорт"},
            {"name": "Завершить спринт в проекте", "type": "работа"},
            {"name": "Выучить 10 новых слов английского", "type": "учёба"},
            {"name": "Отжимания 30 раз", "type": "спорт"},
            {"name": "Ответить на рабочие письма", "type": "работа"}
        ]

        # Загрузка задач
        self.tasks = self.load_tasks()
        if not self.tasks:
            self.tasks = self.default_tasks.copy()

        # История
        self.history = self.load_history()

        # GUI компоненты
        self.create_widgets()

        # Обновление отображения
        self.refresh_task_list()
        self.update_history_list()
        self.update_filter_dropdown()

    def create_widgets(self):
        # Рамка для генерации задач
        frame_top = tk.LabelFrame(self.root, text="Генератор задач", padx=10, pady=10)
        frame_top.pack(fill="x", padx=10, pady=5)

        self.generate_btn = tk.Button(frame_top, text="🎲 Сгенерировать задачу", command=self.generate_task,
                                      bg="#4CAF50", fg="white", font=("Arial", 12, "bold"))
        self.generate_btn.pack()

        self.current_task_label = tk.Label(frame_top, text="Нажмите кнопку, чтобы получить задачу", font=("Arial", 10), fg="gray")
        self.current_task_label.pack(pady=5)

        # Рамка для добавления новой задачи
        frame_add = tk.LabelFrame(self.root, text="Добавить новую задачу", padx=10, pady=10)
        frame_add.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_add, text="Название:").grid(row=0, column=0, sticky="w")
        self.new_task_entry = tk.Entry(frame_add, width=40)
        self.new_task_entry.grid(row=0, column=1, padx=5)

        tk.Label(frame_add, text="Тип:").grid(row=1, column=0, sticky="w")
        self.new_task_type = ttk.Combobox(frame_add, values=["учёба", "спорт", "работа"], width=38)
        self.new_task_type.grid(row=1, column=1, padx=5)
        self.new_task_type.set("учёба")

        self.add_task_btn = tk.Button(frame_add, text="➕ Добавить задачу", command=self.add_task)
        self.add_task_btn.grid(row=2, column=1, pady=5, sticky="e")

        # Рамка для фильтрации
        frame_filter = tk.LabelFrame(self.root, text="Фильтрация", padx=10, pady=10)
        frame_filter.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_filter, text="Тип задачи:").pack(side="left", padx=5)
        self.filter_var = tk.StringVar(value="все")
        self.filter_menu = ttk.Combobox(frame_filter, textvariable=self.filter_var, values=["все", "учёба", "спорт", "работа"], width=15)
        self.filter_menu.pack(side="left", padx=5)
        self.filter_menu.bind("<<ComboboxSelected>>", lambda e: self.refresh_task_list())

        # Рамка для списка задач
        frame_tasks = tk.LabelFrame(self.root, text="Доступные задачи", padx=10, pady=10)
        frame_tasks.pack(fill="both", expand=True, padx=10, pady=5)

        self.task_listbox = tk.Listbox(frame_tasks, height=6)
        self.task_listbox.pack(fill="both", expand=True, side="left")

        scrollbar_tasks = tk.Scrollbar(frame_tasks, orient="vertical", command=self.task_listbox.yview)
        scrollbar_tasks.pack(side="right", fill="y")
        self.task_listbox.config(yscrollcommand=scrollbar_tasks.set)

        # Рамка для истории
        frame_history = tk.LabelFrame(self.root, text="История сгенерированных задач", padx=10, pady=10)
        frame_history.pack(fill="both", expand=True, padx=10, pady=5)

        self.history_listbox = tk.Listbox(frame_history, height=6)
        self.history_listbox.pack(fill="both", expand=True, side="left")

        scrollbar_history = tk.Scrollbar(frame_history, orient="vertical", command=self.history_listbox.yview)
        scrollbar_history.pack(side="right", fill="y")
        self.history_listbox.config(yscrollcommand=scrollbar_history.set)

        # Кнопка очистки истории
        self.clear_history_btn = tk.Button(self.root, text="🗑 Очистить историю", command=self.clear_history, bg="#f44336", fg="white")
        self.clear_history_btn.pack(pady=5)

    def load_tasks(self):
        if os.path.exists("tasks.json"):
            with open("tasks.json", "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def save_tasks(self):
        with open("tasks.json", "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=4)

    def load_history(self):
        if os.path.exists("history.json"):
            with open("history.json", "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def save_history(self):
        with open("history.json", "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=4)

    def refresh_task_list(self):
        self.task_listbox.delete(0, tk.END)
        filter_type = self.filter_var.get()
        for task in self.tasks:
            if filter_type == "все" or task["type"] == filter_type:
                self.task_listbox.insert(tk.END, f"{task['name']} ({task['type']})")

    def update_history_list(self):
        self.history_listbox.delete(0, tk.END)
        for entry in self.history:
            self.history_listbox.insert(tk.END, f"{entry['timestamp']} — {entry['name']} ({entry['type']})")

    def update_filter_dropdown(self):
        types = sorted(set(task["type"] for task in self.tasks))
        self.filter_menu["values"] = ["все"] + types

    def generate_task(self):
        if not self.tasks:
            messagebox.showwarning("Нет задач", "Сначала добавьте хотя бы одну задачу!")
            return

        task = random.choice(self.tasks)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        history_entry = {
            "timestamp": timestamp,
            "name": task["name"],
            "type": task["type"]
        }
        self.history.append(history_entry)
        self.save_history()
        self.update_history_list()

        self.current_task_label.config(text=f"✅ {task['name']} ({task['type']})", fg="#4CAF50")

    def add_task(self):
        name = self.new_task_entry.get().strip()
        task_type = self.new_task_type.get().strip()

        if not name:
            messagebox.showerror("Ошибка", "Название задачи не может быть пустым!")
            return

        if task_type not in ["учёба", "спорт", "работа"]:
            messagebox.showerror("Ошибка", "Тип должен быть: учёба, спорт или работа")
            return

        # Проверка на дубликат
        if any(task["name"].lower() == name.lower() for task in self.tasks):
            messagebox.showwarning("Предупреждение", "Такая задача уже существует!")
            return

        self.tasks.append({"name": name, "type": task_type})
        self.save_tasks()
        self.refresh_task_list()
        self.update_filter_dropdown()
        self.new_task_entry.delete(0, tk.END)
        messagebox.showinfo("Успех", f"Задача '{name}' добавлена!")

    def clear_history(self):
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите очистить всю историю?"):
            self.history.clear()
            self.save_history()
            self.update_history_list()
            self.current_task_label.config(text="История очищена", fg="gray")

if __name__ == "__main__":
    root = tk.Tk()
    app = RandomTaskGenerator(root)
    root.mainloop()
