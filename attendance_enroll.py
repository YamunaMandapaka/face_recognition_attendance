import tkinter as tk
from tkinter import messagebox, filedialog
import json
import pandas as pd

# Path to your enrollment JSON file
json_file_path_enroll = 'database/enroll.json'

# ---------------------------
# Load enrolled students
# ---------------------------
def load_enrollments():
    try:
        with open(json_file_path_enroll, 'r') as file:
            enroll_data = json.load(file)
            students = enroll_data.get("student", {})
            cleaned_students = {sid: str(name) for sid, name in students.items()}
            return cleaned_students
    except FileNotFoundError:
        return {}

# ---------------------------
# Save students back to JSON
# ---------------------------
def save_enrollments(students):
    enroll_data = {"_default": {}, "student": students}
    with open(json_file_path_enroll, 'w') as file:
        json.dump(enroll_data, file, indent=4)

# ---------------------------
# Export students to Excel
# ---------------------------
def export_to_excel(students):
    if not students:
        messagebox.showinfo("Export", "No students to export.")
        return

    file_path = filedialog.asksaveasfilename(defaultextension=".xlsx",
                                             filetypes=[("Excel files", "*.xlsx")],
                                             title="Save as Excel")
    if not file_path:
        return

    # Convert to DataFrame and save as Excel
    df = pd.DataFrame(list(students.items()), columns=["Student ID", "Name"])
    df.to_excel(file_path, index=False)

    messagebox.showinfo("Export", f"Students exported successfully to:\n{file_path}")

# ---------------------------
# GUI Application
# ---------------------------
class EnrollmentManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Enrollment Manager")
        self.root.geometry("600x450")

        tk.Label(root, text="Enrolled Students", font=("Arial", 16)).pack(pady=10)

        self.listbox = tk.Listbox(root, width=70)
        self.listbox.pack(pady=10)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Delete Selected", bg="red", fg="white",
                  command=self.delete_student).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Refresh List", bg="green", fg="white",
                  command=self.refresh_list).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Export to Excel", bg="blue", fg="white",
                  command=self.export_students).grid(row=0, column=2, padx=5)

        self.refresh_list()

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        self.students = load_enrollments()
        if not self.students:
            self.listbox.insert(tk.END, "No students enrolled.")
        else:
            for student_id, name in self.students.items():
                self.listbox.insert(tk.END, f"ID: {student_id} | Name: {name}")

    def delete_student(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Select Student", "Please select a student to delete.")
            return

        selected_text = self.listbox.get(selected[0])
        if "No students enrolled" in selected_text:
            messagebox.showinfo("Info", "No students to delete.")
            return

        try:
            student_id = selected_text.split("|")[0].split(":")[1].strip()
        except IndexError:
            messagebox.showerror("Error", "Failed to parse student ID.")
            return

        name = self.students.get(student_id, "Unknown")

        confirm = messagebox.askyesno("Confirm Delete",
                                      f"Are you sure you want to delete {name} (ID: {student_id})?")
        if confirm:
            if student_id in self.students:
                del self.students[student_id]
                save_enrollments(self.students)
                messagebox.showinfo("Deleted", f"Student {name} (ID: {student_id}) deleted successfully.")
            else:
                messagebox.showwarning("Not Found", f"Student ID {student_id} not found.")
            self.refresh_list()

    def export_students(self):
        export_to_excel(self.students)


# ---------------------------
# Run the application
# ---------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = EnrollmentManager(root)
    root.mainloop()
