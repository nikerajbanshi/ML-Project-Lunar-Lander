# sender.py
import cv2
import numpy as np
import socket
import mediapipe as mp
import os
import time

class ImageSender:
    def __init__(self, host='0.0.0.0', port=12345):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7
        )
        self.server_address = (host, port)
        self.image_path = 'pkoto.jpg'
        self.fist_start_time = None
        self.is_currently_fist = False
        
    def is_fist(self, hand_landmarks):
        finger_tips = [
            self.mp_hands.HandLandmark.INDEX_FINGER_TIP,
            self.mp_hands.HandLandmark.MIDDLE_FINGER_TIP,
            self.mp_hands.HandLandmark.RING_FINGER_TIP,
            self.mp_hands.HandLandmark.PINKY_TIP
        ]
        
        finger_pips = [
            self.mp_hands.HandLandmark.INDEX_FINGER_PIP,
            self.mp_hands.HandLandmark.MIDDLE_FINGER_PIP,
            self.mp_hands.HandLandmark.RING_FINGER_PIP,
            self.mp_hands.HandLandmark.PINKY_PIP
        ]
        
        fist_count = 0
        for tip, pip in zip(finger_tips, finger_pips):
            if hand_landmarks.landmark[tip].y > hand_landmarks.landmark[pip].y:
                fist_count += 1
                
        return fist_count >= 3  

    def detect_gesture(self, hand_landmarks):
        current_is_fist = self.is_fist(hand_landmarks)
        
        if current_is_fist and not self.is_currently_fist:
            self.fist_start_time = time.time()
            self.is_currently_fist = True
            return "FIST_START"
            
        elif not current_is_fist and self.is_currently_fist:
            self.is_currently_fist = False
            if self.fist_start_time and (time.time() - self.fist_start_time) > 0.2:  # Minimum fist hold time
                self.fist_start_time = None
                return "FIST_RELEASE"
                
        return "NONE"

    def send_image(self):
        if not os.path.exists(self.image_path):
            print(f"Error: {self.image_path} not found!")
            return False
            
        try:
            with open(self.image_path, 'rb') as f:
                image_data = f.read()
            
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.connect(self.server_address)
                size = len(image_data)
                sock.send(str(size).encode())
                sock.recv(1024)  
                sock.sendall(image_data)
                return True
        except Exception as e:
            print(f"Error sending image: {e}")
            return False

    def run(self):
        cap = cv2.VideoCapture(1)
        gesture_cooldown = 0
        wait_for_release = False
        
        print("\nMake a fist, hold briefly, then release to send image.png")
        print("Press 'Q' to quit\n")
        
        while cap.isOpened():
            success, image = cap.read()
            if not success:
                continue

            image = cv2.flip(image, 1)
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            results = self.hands.process(rgb_image)

            status_text = "Show hands to begin"
            status_color = (0, 255, 0)  

            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    mp.solutions.drawing_utils.draw_landmarks(
                        image, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                    
                    if gesture_cooldown == 0:
                        gesture = self.detect_gesture(hand_landmarks)
                        
                        if gesture == "FIST_START":
                            status_text = "Hold fist..."
                            status_color = (0, 255, 255) 
                            wait_for_release = True
                        elif gesture == "FIST_RELEASE" and wait_for_release:
                            print("Gesture detected! Sending image...")
                            if self.send_image():
                                print("Image sent successfully!")
                                status_text = "Image sent!"
                                status_color = (0, 255, 0) 
                            else:
                                print("Failed to send image.")
                                status_text = "Send failed!"
                                status_color = (0, 0, 255) 
                            gesture_cooldown = 30
                            wait_for_release = False
                        elif self.is_currently_fist:
                            status_text = "Now release fist"
                            status_color = (0, 255, 255) 
                        else:
                            status_text = "Make a fist to begin"
                            status_color = (255, 255, 0)

            if gesture_cooldown > 0:
                gesture_cooldown -= 1++++++++6

            cv2.putText(image, status_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                       0.7, status_color, 2)

            cv2.imshow('Gesture Image Sender', image)

            if cv2.waitKey(5) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":

    sender = ImageSender(host='192.168.12.21') 
    sender.run()