import socket

def enviar_requisicao(operacao):
    cliente_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente_socket.connect(('localhost', 8000))  # Proxy Reverso
    cliente_socket.send(operacao.encode())
    
    resultado = cliente_socket.recv(1024).decode()
    print("Resultado:", resultado)
    
    cliente_socket.close()

if __name__ == "__main__":
    operacao = input("Digite a operação (ex: 3+4): ")
    enviar_requisicao(operacao)