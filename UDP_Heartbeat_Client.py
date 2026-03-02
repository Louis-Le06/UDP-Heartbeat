import socket
import time

serverName = '127.0.0.1'
serverPort = 12000

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print(f"Heartbeat Client connecting to {serverName}:{serverPort}")
print("Sending heartbeat packets every 1 second...")

sequence_number = 1

try:
    while True:
        send_time = time.time()
        message = f"Heartbeat {sequence_number} {send_time}"

        clientSocket.sendto(message.encode(), (serverName, serverPort))
        print(f"Sent Heartbeat #{sequence_number} at {time.strftime('%H:%M:%S')}")

        sequence_number += 1

        time.sleep(1)

except KeyboardInterrupt:
    print("\n\nClient shutting down...")
finally:
    clientSocket.close()
    print("Client socket closed")