import socket
import psutil

def calcular(operacao):
    try:
        return str(eval(operacao))
    except Exception as e:
        return f"Erro: {e}"

def servidor_status():
    # Servidor de status: retorna a carga de CPU
    status_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    status_socket.bind(('localhost', 9003))
    status_socket.listen(5)
    
    
    while True:
        conn, _ = status_socket.accept()
        conn.send(str(psutil.cpu_percent()).encode())
        conn.close()

def servidor_calculadora():
    calculadora_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    calculadora_socket.bind(('localhost', 9004))
    calculadora_socket.listen(1)
    
    while True:
        conn, _ = calculadora_socket.accept()
        operacao = conn.recv(1024).decode()
        resultado = calcular(operacao)
        conn.send(resultado.encode())
        conn.close()

if __name__ == "__main__":
    # Inicia threads para servidores de cálculo e status
    from threading import Thread
    Thread(target=servidor_status).start()
    Thread(target=servidor_calculadora).start()
