import socket
from util.log import getLogger

logger = getLogger()
print = logger.info
 
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)   
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
 
server_address = ('127.0.0.1', 8000)                                
server_socket.bind(server_address)                                  
server_socket.listen()
server_socket.setblocking(False)

connections = []

#
# 이 코드는 오류남``
#
# Traceback (most recent call last):
#   File "echo_server.py", line 14, in <module>
#     connection, client_address = server_socket.accept()
#   File " python3.8/socket.py", line 292, in accept
#     fd, addr = self._accept()
# BlockingIOError: [Errno 35] Resource temporarily unavailable

try:
    while True:
        connection, client_address = server_socket.accept()                 
        print(f'I got a connection from {client_address}!')
        connections.append(connection)
        for connection in connections:
            buffer = b''
            while buffer[-2:] != b"\r\n":
                data = connection.recv(2)
                if not data:
                    print( "no data recv")
                    break
                else:
                    print(f"   data recv : {data}(={data.decode()})")
                    buffer += data
                    
            print(f"--> {buffer}")
            connection.sendall("--]] ".encode())
        connection.sendall(buffer)
except Exception as e:
    logger.exception("internal error")
finally:
    server_socket.close()