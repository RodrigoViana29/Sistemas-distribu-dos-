import socket
import psutil
import threading

SERVIDORES = [("localhost", 9001), ("localhost", 9002)]  # Exemplo de servidores

def obter_carga():
    # Retorna a carga de CPU (por exemplo, usando psutil)
    return psutil.cpu_percent(interval=1)

def selecionar_servidor():
    menor_carga = float('inf')
    servidor_selecionado = None
    
    for servidor in SERVIDORES:
        carga = obter_carga()  # Aqui, pode ser um pedido de status aos servidores
        if carga < menor_carga:
            menor_carga = carga
            servidor_selecionado = servidor
    
    return servidor_selecionado

def gerenciar_requisicoes():
    proxy_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    proxy_socket.bind(('localhost', 8000))
    proxy_socket.listen(5)
    print("Proxy Reverso aguardando conexões...")

    while True:
        cliente_socket, _ = proxy_socket.accept()
        threading.Thread(target=processar_requisicao, args=(cliente_socket,)).start()

def processar_requisicao(cliente_socket):
    operacao = cliente_socket.recv(1024).decode()
    
    servidor = selecionar_servidor()
    
    # Estabelece conexão com o servidor de cálculo
    servidor_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor_socket.connect(servidor)
    servidor_socket.send(operacao.encode())
    
    resultado = servidor_socket.recv(1024).decode()
    cliente_socket.send(resultado.encode())
    
    servidor_socket.close()
    cliente_socket.close()

if __name__ == "__main__":
    gerenciar_requisicoes()
