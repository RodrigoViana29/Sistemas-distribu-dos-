import xmlrpc.client
import threading
import time

class Client:
    def __init__(self):
        self.binder = xmlrpc.client.ServerProxy("http://localhost:5001/") #obtendo o endereço
        # inicia clientes e salas vazias por motivos meio obvios 
        # que é adicionarmos clientes e salas
        self.clients = None
        self.room_name = None
        self.last_timestamp = time.time() # usando time para os receber as mensagens a cada 2 segundos

    def find_server(self, procedure_name):# colocando o binder para gerenciar os procedimentos
        inf = self.binder.lookup_procedure(procedure_name)
        if inf:
            address,port = inf
            return xmlrpc.client.ServerProxy(f'http://{address}:{port}/', allow_none=True)
        return None
    
    def register_client(self):
        while True:
            # Registra clientes na lista porém verifica se nome do cliente já existe e caso não exista ai sim registra na lista.
            clients = input("Enter a  username (usarname is unique): ")
            server = self.find_server("register_client")
            if server.register_client(clients):
                self.clients = clients
                print("Client registered successfully.")
                break
            else:
                print("Client already in use,try another name.")
   

    def create_room(self):
        # Criando uma sala caso ela já não exista com o nome que foi tentando.
        room_name = input("Enter the name of the room to be created: ")
        server = self.find_server("create_room")
        if server.create_room(room_name):
            print("Room creation has been completed.")
        else:
            print("Room already exists, please try another name to create the room.")
    
    def join_room(self):
        # Entrando na sala que o usuario quer entrar caso a sala existe
        room_name = input("Name of the room you want to enter: ")
        server = self.find_server("join_room")
        res = server.join_room(self.clients, room_name)
        if res:
            clients,messages = res
            self.room_name = room_name
            print("success in entering the room.")
            print("Clients(users) in the room:", clients)
            print("Previous messages:")
            for message in messages:
                print(f"{message['origin']}: {message['content']}")
            threading.Thread(target=self.receive_messages, daemon=True).start()
            # Depois de entrarmos na sala começamos a possibilidade de enviar mensagem por isso self.start_chat
            self.start_chat()
        else:
            print("Room you tried to enter was not found.")
            
    def send_message(self):
        #Envia mensagens para um usuario unicast ou para todos boradcast.
        message = input("Enter the message you want to send in the chat:")
        recip = input("User who wants the message to be sent(Nothing to send to everyone): ")
        server = self.find_server("send_message")
        server.send_message(self.clients, self.room_name, message, recip if recip 
                            else None)
    
    def receive_messages(self):
        # função para os clientes(usuarios) para receber mensagens verificando pelo time a cada 2 segundos
        server = self.find_server("receive_messages")
        while True:
            messages = server.receive_messages(self.clients, self.room_name, self.last_timestamp)
            for message in messages:
                print(f"{message['origin']}: {message['content']}")
                self.last_timestamp = message["timestamp"]
            time.sleep(2) # Esse time verifica as mensagens recebidas a cada 2 segundos
        
    def list_rooms(self):
        # função para listar salas
        server = self.find_server("list_rooms")
        rooms = server.list_rooms()
        print("List of all rooms:", rooms)

    def list_users(self):
        # função para listar usuarios
        server = self.find_server("list_users")
        clients = server.list_users(self.room_name)
        print("All clients(users) in this room:", clients)

    def remove_user(self):
        # função simples para remover um usuario(cliente)
        server = self.find_server("remove_user")
        server.remove_user(self.clients, self.room_name)
        self.room_name = None

    # Observação não tem o remove_room porque a sala é deletada automaticamente quando todos os usarios saim dela por isso não precisa de um 
    # remove_room aqui
    def start_chat(self):
        while True:
            # criando o menu do chat que começa após entrar numa sala existente
            print("__________Menu_Chat___________")
            print(" Digite 1 to send message")
            print(" Digite 2 to list clients(users)")
            print(" Digite 3 to  leave the room")
            command = input("Enter one of the menu_chat commands: ")
            if command == "1":
                self.send_message()
            elif command == "2":
                self.list_users()
            elif command == "3":
                self.remove_user()
                break
            

    def start_login(self):
        # aqui é a funçao que começamos o login do usuario para assim com um nome válido ,ou seja, um nome de usuario unico
        # o usuario pode criar,entrar ou listar salas para assim começar uma conversa no start_chat e ainda a opção de sair do programa
        self.register_client()
        while True:
            print("__________Menu_Login___________")
            print(" Digite 1 to create room")
            print(" Digite 2 to join the room")
            print(" Digite 3 to list rooms")
            print(" Digite 4 to exit the program")
            command = input("Enter a command from the login menu: ")
            if command == "1":
                self.create_room()
            elif command == "2":
                self.join_room()
            elif command == "3":
                self.list_rooms()
            elif command == "4":
                break
            


if __name__ == '__main__':
   cli = Client() # Criando um objeto client
   cli.start_login() # Começando o cliente com login
