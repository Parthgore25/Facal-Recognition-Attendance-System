import cv2
import face_recognition
import numpy as np
import os
from datetime import datetime
from tkinter import messagebox
import serial # <-- NEW
import time   # <-- NEW

def take_attendance(subject, all_subjects):
    if not subject:
        messagebox.showerror("Error", "Please select a subject from the dropdown first!")
        return

    # --- NEW: Determine which files we are writing to ---
    filenames = []
    if subject == "All":
        filenames.append("attendance.csv") # Master log
        for sub in all_subjects:
            filenames.append(f"attendance_{sub.replace(' ', '_')}.csv") # Subject logs
    else:
        filenames.append(f"attendance_{subject.replace(' ', '_')}.csv") # Single subject

    today_date = datetime.now().strftime('%Y-%m-%d')

    # Ensure ALL target files exist with headers
    for fname in filenames:
        if not os.path.isfile(fname):
            with open(fname, 'w') as f:
                f.write("Date,Name,Time\n")

    messagebox.showinfo("Loading", f"Loading AI Encodings for {subject}...\nPress OK to start camera.")
    
    images = []
    classNames = []
    myList = os.listdir('faces')
    
    if not myList:
        messagebox.showwarning("Warning", "No registered students found!")
        return

    for cl in myList:
        curImg = cv2.imread(f'faces/{cl}')
        images.append(curImg)
        classNames.append(os.path.splitext(cl)[0])

    def findEncodings(images_list):
        encodeList = []
        for img in images_list:
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            encodes = face_recognition.face_encodings(img)
            if len(encodes) > 0:
                encodeList.append(encodes[0])
        return encodeList

    # Check the primary file to see who is already logged today
    primary_file = filenames[0]
    logged_today = set()
    with open(primary_file, 'r') as f:
        lines = f.readlines()
        for line in lines[1:]:
            parts = line.strip().split(',')
            if len(parts) >= 3 and parts[0] == today_date:
                logged_today.add(parts[1])

    # --- NEW: Write to all designated files ---
    def mark_in_csv(name):
        now = datetime.now()
        dtString = now.strftime('%H:%M:%S')
        for fname in filenames:
            with open(fname, 'a') as f:
                f.write(f'{today_date},{name},{dtString}\n')
        logged_today.add(name)
        print(f"DEBUG: Successfully logged {name} for {subject}")

    encodeListKnown = findEncodings(images)
    cap = cv2.VideoCapture(0)

    while True:
        success, img = cap.read()
        if not success:
            break
            
        imgS = cv2.resize(img, (0, 0), None, 0.25, 0.25)
        imgS = cv2.cvtColor(imgS, cv2.COLOR_BGR2RGB)

        facesCurFrame = face_recognition.face_locations(imgS)
        encodesCurFrame = face_recognition.face_encodings(imgS, facesCurFrame)

        for encodeFace, faceLoc in zip(encodesCurFrame, facesCurFrame):
            faceDis = face_recognition.face_distance(encodeListKnown, encodeFace)
            matchIndex = np.argmin(faceDis)

            y1, x2, y2, x1 = faceLoc
            y1, x2, y2, x1 = y1*4, x2*4, y2*4, x1*4 

            if faceDis[matchIndex] < 0.50:
                name = classNames[matchIndex].replace('_', ' ')
                
                if name in logged_today:
                    display_text = f"{name} (ALREADY LOGGED)"
                    color = (0, 255, 255) 
                else:
                    mark_in_csv(name)
                    display_text = f"{name} (SUCCESS!)"
                    color = (0, 255, 0) 
            else:
                display_text = "UNKNOWN"
                color = (0, 0, 255) 

            cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
            cv2.putText(img, display_text, (x1, y2+25), cv2.FONT_HERSHEY_COMPLEX, 0.7, (255, 255, 255), 2)

        cv2.imshow(f'Tracking: {subject} - Press "q" to stop', img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()