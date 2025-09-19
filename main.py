# main.py
import tkinter as tk
from tkinter import messagebox, simpledialog
from db import add_task, get_tasks, update_task, delete_task
from task import Task

# ---------------------------
# GUI Setup
# ---------------------------
root = tk.Tk()
root.title("To-Do App")
root.geometry("600x400")

# Listbox to show tasks
task_listbox = tk.Listbox(root, width=80, height=15)
task_listbox.pack(pady=20)

# ---------------------------
# Functions
# ---------------------------
def load_tasks():
    task_listbox.delete(0, tk.END)
    tasks = get_tasks()
    for t in tasks:
        status = "✔" if t[4] else "✖"
        task_listbox.insert(tk.END, f"{t[0]} | {t[1]} | Priority: {t[3]} | {status}")

def add_task_gui():
    title = simpledialog.askstring("Add Task", "Task Title:")
    if title:
        description = simpledialog.askstring("Add Task", "Description (optional):")
        priority = simpledialog.askinteger("Add Task", "Priority (1-5):", minvalue=1, maxvalue=5)
        priority = priority if priority else 1
        task = Task(title, description, priority)
        add_task(task)
        load_tasks()

def delete_task_gui():
    selected = task_listbox.curselection()
    if selected:
        task_text = task_listbox.get(selected[0])
        task_id = int(task_text.split("|")[0].strip())
        delete_task(task_id)
        load_tasks()

def complete_task_gui():
    selected = task_listbox.curselection()
    if selected:
        task_text = task_listbox.get(selected[0])
        task_id = int(task_text.split("|")[0].strip())
        tasks = get_tasks()
        for t in tasks:
            if t[0] == task_id:
                task = Task(t[1], t[2], t[3], completed=True, task_id=t[0])
                update_task(task)
                break
        load_tasks()

def update_task_gui():
    selected = task_listbox.curselection()
    if selected:
        task_text = task_listbox.get(selected[0])
        task_id = int(task_text.split("|")[0].strip())
        tasks = get_tasks()
        for t in tasks:
            if t[0] == task_id:
                title = simpledialog.askstring("Update Task", "New Title:", initialvalue=t[1])
                description = simpledialog.askstring("Update Task", "New Description:", initialvalue=t[2])
                priority = simpledialog.askinteger("Update Task", "New Priority (1-5):", initialvalue=t[3], minvalue=1, maxvalue=5)
                task = Task(title, description, priority, t[4], task_id)
                update_task(task)
                break
        load_tasks()

# ---------------------------
# Buttons
# ---------------------------
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Add Task", width=15, command=add_task_gui).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Update Task", width=15, command=update_task_gui).grid(row=0, column=1, padx=5)
tk.Button(button_frame, text="Delete Task", width=15, command=delete_task_gui).grid(row=0, column=2, padx=5)
tk.Button(button_frame, text="Mark Complete", width=15, command=complete_task_gui).grid(row=0, column=3, padx=5)

# Load tasks initially
load_tasks()

# ---------------------------
# Start GUI
# ---------------------------
root.mainloop()
