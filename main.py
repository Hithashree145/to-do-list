import tkinter as tk
from tkinter import messagebox
from task_manager import add_task, delete_task, complete_task, load_tasks

root = tk.Tk()
root.title("To-Do List")
root.geometry("500x500")

task_entry = tk.Entry(root, width=40, font=("Arial", 12))
task_entry.pack(pady=10)

task_listbox = tk.Listbox(root, width=50, height=15, font=("Arial", 12), selectmode=tk.SINGLE)
task_listbox.pack(pady=10)


def refresh_tasks():
    task_listbox.delete(0, tk.END)
    tasks = load_tasks()

    for task in tasks:
        if task["completed"]:
            task_listbox.insert(tk.END, "✔ " + task["task"])
        else:
            task_listbox.insert(tk.END, task["task"])


def add():
    task = task_entry.get().strip()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return

    add_task(task)
    task_entry.delete(0, tk.END)
    refresh_tasks()


def delete():
    selected = task_listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a task.")
        return

    delete_task(selected[0])
    refresh_tasks()


def complete():
    selected = task_listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a task.")
        return

    complete_task(selected[0])
    refresh_tasks()


tk.Button(root, text="Add Task", width=20, command=add).pack(pady=5)
tk.Button(root, text="Complete Task", width=20, command=complete).pack(pady=5)
tk.Button(root, text="Delete Task", width=20, command=delete).pack(pady=5)

refresh_tasks()

root.mainloop()
