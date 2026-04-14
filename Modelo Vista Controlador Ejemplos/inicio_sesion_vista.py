class Inicio_sesion:
    def __init__(self):
        self.titulo = "Iniciar Sesion..."
        
    def pedir_datos(self):
        nombre = input("DIgite el nombre usuario: ")
        cedula = input("Digite la cedula usuario: ")
        return cedula, nombre  # <--- 
    
    def mostrar_saludo(self, saludo):
        print(saludo)
        
    def mostrar_lista(self, clientes):
        print(" Lista Clientes: ")
        for c in clientes:
            print(f"{c[nombre]} - {c[cedula]} --> {c[saludo]}")
    
    def mensaje_saludo_registrado(self):
        print("Saludo Registrado...")
        
    def mensaje_saludo_noregistrado(self):
        print("Saludo No Registrado...")
    
    