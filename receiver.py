import cv2
import numpy as np
import socket
import os

class ImageReceiver:
    def __init__(self, host='0.0.0.0', port=12345):
        self.server_address = (host, port)

    def start_server(self):
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind(self.server_address)
        server_socket.listen(1)
        print(f"Server listening on {self.server_address}")

        while True:
            print("Waiting for connection...")
            client_socket, client_address = server_socket.accept()
            print(f"Connected to {client_address}")

            try:
                size_data = client_socket.recv(1024)
                size = int(size_data.decode())
                client_socket.send(b"ACK")

                received_data = b""
                while len(received_data) < size:
                    packet = client_socket.recv(4096)
                    if not packet:
                        break
                    received_data += packet

                if len(received_data) == size:
                    image_path = 'received_image.jpg'
                    with open(image_path, 'wb') as f:
                        f.write(received_data)

                    image = cv2.imread(image_path, cv2.IMREAD_COLOR)
                    if image is None:
                        print("Error: Received image is not valid.")
                        continue

                    cv2.imshow('Received Image', image)
                    
                    while True:
                        key = cv2.waitKey(1) & 0xFF
                        if key == 27:
                            break

                    cv2.destroyAllWindows() 

            except Exception as e:
                print(f"Error receiving image: {e}")
            finally:
                client_socket.close()

if __name__ == "__main__":
    receiver = ImageReceiver()
    receiver.start_server()