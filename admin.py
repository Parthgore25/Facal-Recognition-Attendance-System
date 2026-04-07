import tkinter as tk
from tkinter import simpledialog, messagebox
import os
import serial
import time

def clear_attendance(parent_window, subject, all_subjects):
    if not subject:
        messagebox.showerror("Error", "Please select a subject from the dropdown first!")
        return

    password = simpledialog.askstring("Admin Login", "Enter Admin Password:", parent=parent_window, show='*')
    if password is None: 
        return
    if password != "admin123": 
        messagebox.showerror("Access Denied", "Incorrect Password!")
        return

    confirm = messagebox.askyesno("Warning", f"Are you sure you want to CLEAR records for {subject}?\n\nThis cannot be undone!", parent=parent_window)
    if not confirm:
        return

    # --- Get list of files to delete ---
    filenames = []
    if subject == "All":
        filenames.append("attendance.csv")
        for sub in all_subjects:
            filenames.append(f"attendance_{sub.replace(' ', '_')}.csv")
    else:
        filenames.append(f"attendance_{subject.replace(' ', '_')}.csv")
    
    try:
        for fname in filenames:
            with open(fname, 'w') as f:
                f.write("Date,Name,Time\n")
                
        # ================== ARDUINO ADMIN TRIGGER ==================
        try:
            # Connect to the Arduino on COM9
            arduino = serial.Serial('COM9', 9600, timeout=1)
            time.sleep(2) # Give it a second to wake up
            
            # Send the '5' signal to trigger the alternating lights/beeps
            arduino.write(b'5')
            time.sleep(1) # Wait for the flashing to finish playing
            
            arduino.close() # Cleanly close the connection
        except Exception as e:
            print(f"Hardware skipped for Admin wipe: {e}")
        # ===========================================================
                
        messagebox.showinfo("Success", f"Attendance records for {subject} have been completely cleared.")
    except Exception as e:
        messagebox.showerror("Error", f"Could not clear file(s): {e}")