class Usuario:
    # CONSTRUCTOR (__INIT__)
    def __init__(self, dato_nombre, dato_cedula):
        self.nombre = dato_nombre
        self.cedula = dato_cedula
        
    
    # ENCAPSULAMIENTO (GET y SET)
    def get_nombre(self):
        return self.nombre
    
    def set_nobre(self, nuevo_nombre):
        self.nombre = nuevo_nombre
    
    def get_cedula(self):
        return self.cedula
    
    def set_cedula(self, nueva_cedula):
        self.cedula = nueva_cedula
        
    # METODOS DE RESPONSABILIDAD
    def ver_info(self):
        info = f"Cedula es : {self.cedula}  -- Nombre es : {self.nombre}"
        return info