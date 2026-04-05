import cv2
import os
import tkinter as tk
from tkinter import messagebox, simpledialog

def register_student(parent_window):
    """
    Handles capturing a new student's face and saving it to the dataset.
    """
    # 1. Get Student Name using a popup dialog
    name = simpledialog.askstring("Input", "Enter Student Full Name:", parent=parent_window)
    
    if name:
        # 2. Initialize the webcam
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            messagebox.showerror("Camera Error", "Could not open webcam. Please check your connection.")
            return

        messagebox.showinfo("Instructions", "Look at the camera.\nPress the 's' key on your keyboard to capture and save your photo.")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                messagebox.showerror("Camera Error", "Failed to grab frame.")
                break
                
            # Show the live feed
            cv2.imshow("Registering - Press 's' to save", frame)
            
            # Wait for the 's' key to be pressed
            if cv2.waitKey(1) & 0xFF == ord('s'):
                # Format the name (e.g., "John Doe" becomes "JOHN_DOE")
                formatted_name = name.replace(' ', '_').upper()
                img_path = f"faces/{formatted_name}.jpg"
                
                # Save the image
                cv2.imwrite(img_path, frame)
                messagebox.showinfo("Success", f"Student '{name.upper()}' registered successfully!")
                break
        
        # 3. Clean up and close the camera window
        cap.release()
        cv2.destroyAllWindows()