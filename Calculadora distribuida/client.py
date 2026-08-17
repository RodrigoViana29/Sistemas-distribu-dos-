import socket

class Client:
    def __init__(self, host='localhost', port=5000):
        self.lb_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.lb_socket.connect((host, port))

    def send_request(self, expression):
        self.lb_socket.send(expression.encode())
        response = self.lb_socket.recv(1024).decode()
        print(f'Response: {response}')

    def close(self):
        self.lb_socket.close()

if __name__ == "__main__":
    client = Client()
    while True:
        expr = input("Entre com a expressão (e.x., 2 + 2) ou 'exit' para sair: ")
        if expr.lower() == 'exit':
            client.close()
            break
        client.send_request(expr)
