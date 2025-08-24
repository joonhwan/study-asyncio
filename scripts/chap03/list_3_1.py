import socket
 
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)   # ❶
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
 
server_address = ('127.0.0.1', 8000)                                # ❷
server_socket.bind(server_address)                                  # ❸
server_socket.listen()
 
connection, client_address = server_socket.accept()                 # ❹
print(f'I got a connection from {client_address}!')

# ❶ Create a TCP server socket.
# ❷ Set the address of the socket to 127.0.0.1:8000.
# ❸ Listen for connections or “open the post office.”
# ❹ Wait for a connection and assign the client a PO box.
