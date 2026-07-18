import cv2
import numpy as np
import mediapipe as mp
import requests
import threading
import time
from src.oximeter_engine import PulseOximeterEngine

# Target destination of your fhir-hospital-pipeline server microservice
FHIR_PIPELINE_URL = "http://127.0.0"
last_transmission_time = 0
TRANSMISSION_INTERVAL = 3.0 # Throttle network traffic to once every 3 seconds

def send_fhir_telemetry(bpm, spo2):
    """Executes an asynchronous background POST request to the local FHIR ingestion gateway."""
    def network_worker():
        payload = {
            "patient_id": "PT-OAHU-96801",
            "vital_type": "Heart Rate & SpO2 Integration",
            "value": float(bpm),
            "unit": "bpm",
            "loinc_code": "8867-4"
        }
        try:
            response = requests.post(FHIR_PIPELINE_URL, json=payload, timeout=2)
            if response.status_code == 201:
                print(f"[KAPOLEI BIOFORGE SUITE] Live Edge AI data transmitted seamlessly to FHIR pipeline: {bpm} BPM")
        except requests.RequestException:
            # Fails silently into terminal view if hospital server app.py isn't running yet
            print("[KAPOLEI BIOFORGE SUITE] Server connection offline. Retrying channel handshake...")

    threading.Thread(target=network_worker, daemon=True).start()

def main():
    global last_transmission_time
    mp_face_detection = mp.solutions.face_detection
    face_detection = mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.6)
    
    engine = PulseOximeterEngine(buffer_size=120)
    cap = cv2.VideoCapture(0)
    
    print("[SYSTEM] Booting Connected Edge AI Pulse Engine. Press 'q' inside video frame to exit.")
    
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            break
            
        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape
        
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_detection.process(rgb_frame)
        
        bpm, spo2 = 0.0, 0.0
        mask = np.zeros((h, w), dtype=np.uint8)
        
        if results.detections:
            for detection in results.detections:
                bboxC = detection.location_data.relative_bounding_box
                xmin = int(bboxC.xmin * w)
                ymin = int(bboxC.ymin * h)
                width = int(bboxC.width * w)
                height = int(bboxC.height * h)
                
                roi_xmin = max(0, xmin + int(width * 0.25))
                roi_xmax = min(w, xmin + int(width * 0.75))
                roi_ymin = max(0, ymin + int(height * 0.05))
                roi_ymax = min(h, ymin + int(height * 0.25))
                
                cv2.rectangle(frame, (xmin, ymin), (xmin+width, ymin+height), (255, 180, 100), 2)
                cv2.rectangle(frame, (roi_xmin, roi_ymin), (roi_xmax, roi_ymax), (100, 255, 100), 1)
                
                mask[roi_ymin:roi_ymax, roi_xmin:roi_xmax] = 255
                engine.process_frame(frame, mask)
                bpm, spo2 = engine.calculate_vitals()
                
                # Check metrics & interval triggers before initiating background network pipe
                current_time = time.time()
                if bpm > 40 and (current_time - last_transmission_time > TRANSMISSION_INTERVAL):
                    send_fhir_telemetry(bpm, spo2)
                    last_transmission_time = current_time
                
        status_text = f"Heart Rate: {bpm if bpm > 0 else 'Calculating...'} BPM"
        spo2_text = f"SpO2 Saturation: {spo2 if spo2 > 0 else 'Calculating...'} %"
        network_text = "FHIR Pipeline: Syncing active..." if bpm > 0 else "FHIR Pipeline: Waiting for signal..."
        
        cv2.putText(frame, status_text, (20, 40), cv2.FONT_HERSHEY_DUPLEX, 0.8, (100, 255, 100), 2)
        cv2.putText(frame, spo2_text, (20, 75), cv2.FONT_HERSHEY_DUPLEX, 0.8, (255, 150, 100), 2)
        cv2.putText(frame, network_text, (20, 110), cv2.FONT_HERSHEY_DUPLEX, 0.5, (255, 255, 255), 1)
        
        cv2.imshow("Kapolei BioForge Connected Edge App", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
    cap.release()
    cv2.destroyAllWindows()
    face_detection.close()

if __name__ == "__main__":
    main()
