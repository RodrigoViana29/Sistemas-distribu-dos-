import socket
import threading

class CalculatorServer:
    def __init__(self, host='localhost', port=5002):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind((host, port))
        self.server_socket.listen(5)
        print(f'Calculator Server running on {host}:{port}')

    def calculate(self, request):
        try:
            # Simples parser de expressão
            result = eval(request)
            return str(result)
        except Exception as e:
            return f'Error: {str(e)}'

    def handle_client(self, client_socket):
        request = client_socket.recv(1024).decode()
        print(f'Received calculation request: {request}')
        response = self.calculate(request)
        client_socket.send(response.encode())
        client_socket.close()

    def run(self):
        while True:
            client_socket, addr = self.server_socket.accept()
            print(f'Accepted connection from {addr}')
            threading.Thread(target=self.handle_client, args=(client_socket,)).start()

if __name__ == "__main__":
    server = CalculatorServer()
    server.run()
