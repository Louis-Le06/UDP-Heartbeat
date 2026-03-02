import socket
import time

timeout = 5
clients = {}

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(("127.0.0.1", 12000))
sequence_number = 0

try:
    print("Server listening for heartbeats...")
    while True:
        try:
            server_socket.settimeout(1)
            message, client_address = server_socket.recvfrom(1024)
            current_time = time.time()

            clients[client_address] = current_time

            sequence_number += 1
            print(f'Heartbeat #{sequence_number} from {client_address} at {time.strftime('%H:%M:%S')}')


        except socket.timeout:
            new_current_time = time.time()
            dead_clients = []

            for client_address, last_heartbeat in clients.items():
                time_last = new_current_time - last_heartbeat

                if time_last > timeout:
                    dead_clients.append((client_address, time_last))

            for client_address, time_last in dead_clients:
                print(f'Client {client_address} is dead')
                print(f'No heartbeat for {time_last} seconds')
                del clients[client_address]
except KeyboardInterrupt:
    print("\nServer stopped")
finally:
    server_socket.close()
    print("Server socket closed")