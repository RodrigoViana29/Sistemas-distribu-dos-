import socket
import threading

class LoadBalancer:
    def __init__(self, host='localhost', port=5000):
        self.servers = [('localhost', 5001), ('localhost', 5002)]
        self.server_index = 0

        self.lb_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.lb_socket.bind((host, port))
        self.lb_socket.listen(5)
        print(f'Load Balancer running on {host}:{port}')

    def handle_client(self, client_socket):
        request = client_socket.recv(1024).decode()
        print(f'Received request: {request}')

        # Escolhe um servidor baseado em round-robin onde através do round robin consegue determinar qual é o servidor com menor carga 
        # e assim encaminhar diretamente para ele assim sem precisar ficar perguntando a carga de CPU aos servidores.
        server = self.servers[self.server_index]
        self.server_index = (self.server_index + 1) % len(self.servers)

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.connect(server)
            server_socket.send(request.encode())
            response = server_socket.recv(1024).decode()

        client_socket.send(response.encode())
        client_socket.close()

    def run(self):
        while True:
            client_socket, addr = self.lb_socket.accept()
            print(f'Accepted connection from {addr}')
            threading.Thread(target=self.handle_client, args=(client_socket,)).start()

if __name__ == "__main__":
    lb = LoadBalancer()
    lb.run()
