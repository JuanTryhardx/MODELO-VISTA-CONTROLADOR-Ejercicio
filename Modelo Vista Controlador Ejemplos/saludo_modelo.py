class Saludo:
    def __init__(self, dato_usuario):
        self.usuario = dato_usuario
        
    def get_saludo(self):
        return self.saludo
    
    def set_saludo(self, nuevo_saludo):
        self.saludo = nuevo_saludo
        
    def agregar_saludo(self):
        self.saludo = []
        self.saludo.append(self.saludo)
        
    def ver_info(self):
        for mensaje in self.saludo:
            texto += f"Saludo: {mensaje}"
        return texto
    