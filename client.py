#Basic socket client with python by Burak "paradass" Görez

import socket

class Client:
    def __init__(self,host:str,port:int):
        self.HOST = host
        self.PORT = port
    
    def connect(self):
        client_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        client_socket.connect((self.HOST,self.PORT))

        while True:
            request = str(input("Request: "))
            client_socket.sendall(request.encode())
            response:str = client_socket.recv(1024).decode()
            print(f"Response: {response}\n")

client = Client("127.0.0.1",12345)
client.connect()