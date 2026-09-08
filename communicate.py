import socket

class communication:
    def __init__(self, port):
        self.con = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.con.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.con.bind(('127.0.0.1', port))
        self.con.listen(2)
    
    def listen(self):
        conn, addr = self.con.accept()
        data = conn.recv(1024)
        conn.close()
        return data.decode()
