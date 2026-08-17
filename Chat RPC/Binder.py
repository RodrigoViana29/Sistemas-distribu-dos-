import xmlrpc.server

class Binder:
    def __init__(self):
        self.procedures = {}

    def register_procedure(self, procedure_name, address, port):
        # Permite que o servidor registre os métodos RPC disponíveis, associando-os a um nome, endereço IP e porta.
        self.procedures[procedure_name] = (address, port)
        return True

    def lookup_procedure(self, procedure_name):
        # Procura o endereço e a porta de um procedimento remoto, permite que os clientes descubram o endereço e a porta de um procedimento
        # remoto pelo nome. 
        return self.procedures.get(procedure_name, None)

def run_binder():
    server = xmlrpc.server.SimpleXMLRPCServer(("localhost", 5001))
    binder = Binder()
    server.register_function(binder.register_procedure, "register_procedure")
    server.register_function(binder.lookup_procedure, "lookup_procedure")
    print("Binder is running on port 5001...")
    server.serve_forever()

if __name__ == "__main__":
    run_binder()
