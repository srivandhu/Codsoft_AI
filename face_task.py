import cv2
import os
import pandas as pd
from deepface import DeepFace

PEOPLE_FACES_DIR = "people_faces"
VIDEO_PATH = "interview.mp4"
OUTPUT_PATH = "final_output.mp4"

def main():
    print("--- Step 1: Initializing Stricter Face Detector ---")
 
    face_cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(face_cascade_path)
    
    if face_cascade.empty():
        print("Error: Could not load face detection XML blueprint!")
        return

    if not os.path.exists(PEOPLE_FACES_DIR):
        print(f"Error: Folder '{PEOPLE_FACES_DIR}' not found!")
        return

    cap = cv2.VideoCapture(VIDEO_PATH)
    if not cap.isOpened():
        print(f"Error: Could not open video file {VIDEO_PATH}")
        return

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(OUTPUT_PATH, fourcc, fps, (width, height))

    print(f"--- Step 2: Processing Video & Matching Names ---")
    frame_count = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1
    
        if frame_count % 3 == 1:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
           
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=8, minSize=(60, 60))
            
            current_frame_predictions = []
            
            for (x, y, w, h) in faces:
                face_img = frame[y:y+h, x:x+w]
                name = "Unknown"
                
                try:
                  
                    result = DeepFace.find(img_path=face_img, db_path=PEOPLE_FACES_DIR, enforce_detection=False, silent=True)
                    
                    if len(result) > 0 and not result[0].empty:
                      
                        matched_path = result[0].iloc[0]['identity']
                        file_name = os.path.basename(matched_path)
                        
                        name = os.path.splitext(file_name)[0].replace("_", " ")
                except Exception as e:
                    
                    pass
                
                current_frame_predictions.append(((x, y, w, h), name))

        for ((x, y, w, h), name) in current_frame_predictions:
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            
            
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
            
           
            cv2.rectangle(frame, (x, y + h - 25), (x + w, y + h), color, cv2.FILLED)
            cv2.putText(frame, name, (x + 6, y + h - 6), cv2.FONT_HERSHEY_DUPLEX, 0.5, (255, 255, 255), 1)

        out.write(frame)
        
        if frame_count % 50 == 0:
            print(f"Successfully processed {frame_count} frames...")

    cap.release()
    out.release()
    print(f"--- SUCCESS: Video saved as {OUTPUT_PATH} ---")

if __name__ == "__main__":
    main()