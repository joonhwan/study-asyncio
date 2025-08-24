import selectors
import socket
from util.log import getLogger

logger = getLogger()
print = logger.info

server_address = ('127.0.0.1', 8000)                                 

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)   
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.setblocking(False)
server_socket.bind(server_address)                                  
server_socket.listen()

selector = selectors.DefaultSelector()
selector.register(server_socket, selectors.EVENT_READ)

PROMPT = "> ".encode() 
socket_to_address = {}
while True:
    events = selector.select(timeout=1)
    if not events: 
        print("Waiting for a connection...")
        continue
    
    for event, _ in events:
        event_socket = event.fileobj
        if event_socket == server_socket:
            connection, client_address = server_socket.accept()
            print(f'I got a connection from {client_address}!')
            connection.setblocking(False)
            connection.send(PROMPT)
            selector.register(connection, selectors.EVENT_READ)
            socket_to_address[connection.fileno()] = client_address
        elif isinstance(event_socket, socket.socket):
            data = event_socket.recv(1024)
            if data is None:
                event_socket.close()
            else:
                event_address = socket_to_address[event_socket.fileno()]
                print(f"from {event_address=} : {data=}")
                event_socket.send(PROMPT)
                event_socket.send(data)
