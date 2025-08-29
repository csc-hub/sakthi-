import tkinter as tk
from tkinter import ttk, messagebox

# Store students in a list of dictionaries
students = []

# Main Application Class
class StudentManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Record Management System")
        self.root.geometry("700x400")

        # Form Labels and Entries
        self.id_label = tk.Label(root, text="Student ID:")
        self.id_label.grid(row=0, column=0, padx=10, pady=5)
        self.id_entry = tk.Entry(root)
        self.id_entry.grid(row=0, column=1, pady=5)

        self.name_label = tk.Label(root, text="Name:")
        self.name_label.grid(row=1, column=0, padx=10, pady=5)
        self.name_entry = tk.Entry(root)
        self.name_entry.grid(row=1, column=1, pady=5)

        self.age_label = tk.Label(root, text="Age:")
        self.age_label.grid(row=2, column=0, padx=10, pady=5)
        self.age_entry = tk.Entry(root)
        self.age_entry.grid(row=2, column=1, pady=5)

        self.grade_label = tk.Label(root, text="Grade:")
        self.grade_label.grid(row=3, column=0, padx=10, pady=5)
        self.grade_entry = tk.Entry(root)
        self.grade_entry.grid(row=3, column=1, pady=5)

        # Buttons
        self.add_button = tk.Button(root, text="Add", command=self.add_student)
        self.add_button.grid(row=4, column=0, pady=10)

        self.update_button = tk.Button(root, text="Update", command=self.update_student)
        self.update_button.grid(row=4, column=1, pady=10)

        self.delete_button = tk.Button(root, text="Delete", command=self.delete_student)
        self.delete_button.grid(row=4, column=2, pady=10)

        self.clear_button = tk.Button(root, text="Clear", command=self.clear_form)
        self.clear_button.grid(row=4, column=3, pady=10)

        # Treeview for displaying records
        self.tree = ttk.Treeview(root, columns=("ID", "Name", "Age", "Grade"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Age", text="Age")
        self.tree.heading("Grade", text="Grade")
        self.tree.column("ID", width=70)
        self.tree.column("Name", width=150)
        self.tree.column("Age", width=70)
        self.tree.column("Grade", width=70)
        self.tree.grid(row=5, column=0, columnspan=4, padx=10, pady=10)

        self.tree.bind("<ButtonRelease-1>", self.load_selected)

    def add_student(self):
        student = {
            "ID": self.id_entry.get(),
            "Name": self.name_entry.get(),
            "Age": self.age_entry.get(),
            "Grade": self.grade_entry.get()
        }

        if not all(student.values()):
            messagebox.showerror("Input Error", "All fields are required!")
            return

        students.append(student)
        self.refresh_table()
        self.clear_form()

    def update_student(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Select Record", "Please select a record to update.")
            return

        for i, student in enumerate(students):
            if student["ID"] == self.tree.item(selected)["values"][0]:
                students[i] = {
                    "ID": self.id_entry.get(),
                    "Name": self.name_entry.get(),
                    "Age": self.age_entry.get(),
                    "Grade": self.grade_entry.get()
                }
                break

        self.refresh_table()
        self.clear_form()

    def delete_student(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Select Record", "Please select a record to delete.")
            return

        sid = self.tree.item(selected)["values"][0]
        for i, student in enumerate(students):
            if student["ID"] == sid:
                del students[i]
                break

        self.refresh_table()
        self.clear_form()

    def clear_form(self):
        self.id_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.grade_entry.delete(0, tk.END)

    def load_selected(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected)["values"]
            self.id_entry.delete(0, tk.END)
            self.id_entry.insert(0, values[0])
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, values[1])
            self.age_entry.delete(0, tk.END)
            self.age_entry.insert(0, values[2])
            self.grade_entry.delete(0, tk.END)
            self.grade_entry.insert(0, values[3])

    def refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for student in students:
            self.tree.insert("", tk.END, values=(student["ID"], student["Name"], student["Age"], student["Grade"]))


# Run the application
root = tk.Tk()
app = StudentManagementApp(root)
root.mainloop()
