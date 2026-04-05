import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

def view_attendance(parent_window, subject):
    if not subject:
        messagebox.showerror("Error", "Please select a subject from the dropdown first!")
        return

    # --- NEW: Direct to the correct file ---
    if subject == "All":
        filename = "attendance.csv"
        display_title = "All Subjects (Master Log)"
    else:
        filename = f"attendance_{subject.replace(' ', '_')}.csv"
        display_title = subject

    view_window = tk.Toplevel(parent_window)
    view_window.title(f"{display_title} Records")
    view_window.geometry("600x400")
    view_window.configure(bg="#282A36")

    lbl = tk.Label(view_window, text=f"Log: {display_title}", font=("Arial", 16, "bold"), bg="#282A36", fg="#50FA7B")
    lbl.pack(pady=10)

    cols = ("Date", "Name", "Time")
    tree = ttk.Treeview(view_window, columns=cols, show='headings', height=15)
    tree.heading("Date", text="Date")
    tree.heading("Name", text="Student Name")
    tree.heading("Time", text="Check-in Time")
    
    tree.column("Date", anchor="center", width=120)
    tree.column("Name", anchor="center", width=200)
    tree.column("Time", anchor="center", width=120)
    tree.pack(pady=10, padx=20, fill="both", expand=True)

    try:
        if not os.path.isfile(filename):
            tree.insert("", "end", values=("No data", "No class data yet.", "-"))
            return

        with open(filename, "r") as f:
            reader = csv.reader(f)
            records_found = False
            for row in reader:
                if not row or len(row) < 2:
                    continue
                if row[0].strip().lower() == "date":
                    continue
                if len(row) == 2:
                    tree.insert("", "end", values=("Legacy Data", row[0].strip(), row[1].strip()))
                else:
                    tree.insert("", "end", values=(row[0].strip(), row[1].strip(), row[2].strip()))
                records_found = True
                
            if not records_found:
                tree.insert("", "end", values=("-", "No students logged", "-"))

    except Exception as e:
        messagebox.showerror("Error", f"Could not read attendance file: {e}")