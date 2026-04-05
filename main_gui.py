import tkinter as tk
from tkinter import ttk, messagebox
import os

import register
import attendance
import viewer
import admin

class ColorfulAttendanceApp:
    def __init__(self, window):
        self.window = window
        self.window.title("RAIT - Face Recognition Attendance")
        self.window.geometry("900x650")
        self.window.configure(bg="#1E1E2E") 

        if not os.path.exists('faces'):
            os.makedirs('faces')

        # ================= HEADER & WELCOME =================
        header_frame = tk.Frame(window, bg="#282A36", bd=2, relief="ridge")
        header_frame.pack(fill="x", padx=10, pady=10)
        tk.Label(header_frame, text="Ramrao Adik Institute of Technology", font=("Arial", 20, "bold"), fg="#50FA7B", bg="#282A36").pack(pady=5)
        tk.Label(window, text="Welcome to the Face Recognition Based\nAttendance Management System", font=("Arial", 22, "bold"), fg="#F1FA8C", bg="#1E1E2E").pack(pady=20)

        # ================= SUBJECT SELECTOR =================
        subject_frame = tk.Frame(window, bg="#1E1E2E")
        subject_frame.pack(pady=5)
        tk.Label(subject_frame, text="Select Active Subject: ", font=("Arial", 14, "bold"), bg="#1E1E2E", fg="white").pack(side="left")
        
        # --- NEW: Define the master list of subjects here ---
        self.all_subjects = ["Computer Science", "Mathematics", "Physics", "English"]
        
        self.subject_var = tk.StringVar()
        self.subject_dropdown = ttk.Combobox(subject_frame, textvariable=self.subject_var, font=("Arial", 12), state="readonly", width=20)
        
        # --- NEW: Add "All" to the front of the list ---
        self.subject_dropdown['values'] = ["All"] + self.all_subjects
        self.subject_dropdown.current(0) 
        self.subject_dropdown.pack(side="left", padx=10)

        # ================= MAIN MODULES FRAME =================
        content_frame = tk.Frame(window, bg="#1E1E2E")
        content_frame.pack(expand=True, fill="both", padx=20)

        # 1. Register Panel 
        reg_frame = tk.Frame(content_frame, bg="#FFB86C", highlightbackground="#FF79C6", highlightthickness=3)
        reg_frame.place(relx=0.18, rely=0.5, anchor="center", width=220, height=250)
        tk.Label(reg_frame, text="👤+", font=("Arial", 65), bg="#FFB86C", fg="#282A36").pack(pady=20)
        tk.Button(reg_frame, text="Register a new student", font=("Arial", 11, "bold"), bg="#282A36", fg="#FFB86C", command=lambda: register.register_student(self.window), relief="flat", cursor="hand2").pack(side="bottom", fill="x", pady=15, padx=15)

        # 2. Take Attendance Panel 
        att_frame = tk.Frame(content_frame, bg="#8BE9FD", highlightbackground="#BD93F9", highlightthickness=3)
        att_frame.place(relx=0.5, rely=0.5, anchor="center", width=220, height=250)
        tk.Label(att_frame, text="👤✓", font=("Arial", 65), bg="#8BE9FD", fg="#282A36").pack(pady=20)
        # --- NEW: Passing self.all_subjects to the attendance module ---
        tk.Button(att_frame, text="Take Attendance", font=("Arial", 11, "bold"), bg="#282A36", fg="#8BE9FD", command=lambda: attendance.take_attendance(self.subject_var.get(), self.all_subjects), relief="flat", cursor="hand2").pack(side="bottom", fill="x", pady=15, padx=15)

        # 3. View Attendance Panel 
        view_frame = tk.Frame(content_frame, bg="#50FA7B", highlightbackground="#8BE9FD", highlightthickness=3)
        view_frame.place(relx=0.82, rely=0.5, anchor="center", width=220, height=250)
        tk.Label(view_frame, text="👤📝", font=("Arial", 65), bg="#50FA7B", fg="#282A36").pack(pady=20)
        tk.Button(view_frame, text="View Attendance", font=("Arial", 11, "bold"), bg="#282A36", fg="#50FA7B", command=lambda: viewer.view_attendance(self.window, self.subject_var.get()), relief="flat", cursor="hand2").pack(side="bottom", fill="x", pady=15, padx=15)

        # ================= ADMIN & EXIT =================
        # --- NEW: Passing self.all_subjects to the admin module ---
        tk.Button(window, text="🗑️ Clear Records (Admin)", font=("Arial", 11, "bold"), bg="#FF5555", fg="#282A36", width=25, command=lambda: admin.clear_attendance(self.window, self.subject_var.get(), self.all_subjects), relief="flat", cursor="hand2").pack(side="bottom", pady=(0, 15))
        tk.Button(window, text="EXIT", font=("Arial", 14, "bold"), bg="#FF5555", fg="white", activebackground="#FF0000", activeforeground="white", width=15, command=window.quit, relief="flat", cursor="hand2").pack(side="bottom", pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    app = ColorfulAttendanceApp(root)
    root.mainloop()