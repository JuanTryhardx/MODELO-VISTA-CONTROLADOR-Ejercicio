from usuario_modelo import Usuario
from saludo_modelo import Saludo
from inicio_sesion_vista import Inicio_sesion

class Controlador:
    def __init__(self):
        self.obj_inicio_sesion = Inicio_sesion()
        self.obj_usuario = ""
        self.obj_saludo = Saludo()
        
    def inciar_programa(self):
        cedula, nombre = self.obj_inicio_sesion.pedir_datos()
        self.obj_usuario = Usuario(nombre, cedula) # OBJ USUARIO
        self.obj_usuario.ver_info()
        
    def crear_mensaje(self):
        if self.obj_saludo.get_saludo():
            self.obj_saludo.set_saludo("Hola Buenos Dias..")
            self.obj_saludo.agregar_saludo()
            self.obj_inicio_sesion.mensaje_saludo_registrado()
        else: 
            self.obj_inicio_sesion.mensaje_saludo_noregistrado()
            
    def crear_nuevos_saludos(self):
        
            
        
        
            
    