class Basedatos:
    def __init__(self):
        self.clientes = []
        
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)
        
    def obtener_clientes(self):
        return self.clientes
        
        