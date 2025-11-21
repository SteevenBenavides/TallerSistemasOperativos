# Estructuras de datos del sistema de archivos
# ============================================================================

class Superbloque:
    """
    Superbloque: Almacena metadata global del sistema de archivos
    Similar a la clase Superblock en Java
    """
    def __init__(self):
        self.total_bloques = 128
        self.total_inodos = 32
        self.bloques_libres = 128
        self.inodos_libres = 32
        self.tamano_bloque = 1024  # bytes
    
    def __str__(self):
        return f"Superbloque(Bloques: {self.bloques_libres}/{self.total_bloques}, Inodos: {self.inodos_libres}/{self.total_inodos})"


class Inodo:
    """
    Inodo: Representa un archivo en el sistema
    Similar a la clase Inode en Java
    """
    def __init__(self):
        self.ocupado = False
        self.nombre = ""
        self.tamano = 0  # bytes
        self.punteros_directos = [-1] * 12
        self.puntero_indirecto = -1
        self.bloques_usados = 0
        self.fecha_creacion = ""
    
    def __str__(self):
        return f"Inodo({self.nombre}, {self.tamano/1024:.1f}KB, Bloques: {self.bloques_usados})"


class Bloque:
    """
    Bloque: Representa un bloque de 1KB en el disco
    Similar a la clase Block en Java
    """
    def __init__(self):
        self.ocupado = False
        self.datos = bytearray(1024)
        self.es_indirecto = False
        self.punteros = [-1] * 256
    
    def __str__(self):
        tipo = "Indirecto" if self.es_indirecto else "Datos"
        estado = "Ocupado" if self.ocupado else "Libre"
        return f"Bloque({tipo}, {estado})"