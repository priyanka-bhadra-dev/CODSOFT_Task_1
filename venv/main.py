import tkinter as tk
from tkinter import messagebox, scrolledtext
import os

TODO_FILE = 'gui_todos.txt' 

class TodoApp:
    def __init__(self, master):
        self.master = master
        master.title("Tkinter To-Do List")
        master.geometry("450x450") 
        master.resizable(False, False)

        self.tasks = []
        self.load_tasks()

        

        
        self.task_entry = tk.Entry(master, width=45, font=('Arial', 12))
        self.task_entry.pack(pady=10)

    
        button_frame = tk.Frame(master)
        button_frame.pack(pady=5)

        self.add_button = tk.Button(button_frame, text="Add Task", command=self.add_task, font=('Arial', 10))
        self.add_button.pack(side=tk.LEFT, padx=5)

        self.complete_button = tk.Button(button_frame, text="Mark Complete", command=self.mark_task_complete, font=('Arial', 10))
        self.complete_button.pack(side=tk.LEFT, padx=5)

        self.delete_button = tk.Button(button_frame, text="Delete Task", command=self.delete_task, font=('Arial', 10))
        self.delete_button.pack(side=tk.LEFT, padx=5)

        
        self.task_listbox = tk.Listbox(master, width=50, height=15, font=('Arial', 12), selectmode=tk.SINGLE)
        self.task_listbox.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        self.update_task_listbox() 

    def load_tasks(self):
        """Loads tasks from the todo file."""
        if os.path.exists(TODO_FILE):
            with open(TODO_FILE, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line:
                        parts = line.split('|')
                        if len(parts) == 2:
                            task_text = parts[0]
                            completed = parts[1].lower() == 'true'
                            self.tasks.append({'task': task_text, 'completed': completed})

    def save_tasks(self):
        """Saves tasks to the todo file."""
        with open(TODO_FILE, 'w') as f:
            for task in self.tasks:
                f.write(f"{task['task']}|{task['completed']}\n")

    def update_task_listbox(self):
        """Refreshes the Listbox with current tasks."""
        self.task_listbox.delete(0, tk.END) 
        for i, task in enumerate(self.tasks):
            status = "✓ " if task['completed'] else "  " 
            display_text = f"{status}{task['task']}"
            self.task_listbox.insert(tk.END, display_text)
            if task['completed']:
                
                self.task_listbox.itemconfig(tk.END, fg='gray')

    def add_task(self):
        """Adds a new task."""
        task_text = self.task_entry.get().strip()
        if task_text:
            self.tasks.append({'task': task_text, 'completed': False})
            self.task_entry.delete(0, tk.END)
            self.save_tasks()
            self.update_task_listbox()
        else:
            messagebox.showwarning("Input Error", "Task cannot be empty!")

    def mark_task_complete(self):
        """Marks the selected task as complete."""
        try:
            selected_index = self.task_listbox.curselection()[0]
            self.tasks[selected_index]['completed'] = not self.tasks[selected_index]['completed']
            self.save_tasks()
            self.update_task_listbox()
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to mark complete.")

    def delete_task(self):
        """Deletes the selected task."""
        try:
            selected_index = self.task_listbox.curselection()[0]
            task_to_delete = self.tasks.pop(selected_index)
            self.save_tasks()
            self.update_task_listbox()
            messagebox.showinfo("Task Deleted", f"Task '{task_to_delete['task']}' deleted.")
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to delete.")


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop() 