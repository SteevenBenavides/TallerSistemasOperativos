# Clase principal del sistema de archivos
# ============================================================================

from estructuras import Superbloque, Inodo, Bloque
from gestor_archivos import GestorArchivos
from visualizador import Visualizador
from analizador import Analizador

class SistemaArchivosExt:
    """
    SistemaArchivosExt: Clase principal que integra todo el sistema
    Similar a la clase FileSystem en Java
    """
    
    def __init__(self):
        # Estructuras de datos
        self.superbloque = Superbloque()
        self.inodos = [Inodo() for _ in range(32)]
        self.bloques = [Bloque() for _ in range(128)]
        self.bitmap_inodos = [False] * 32
        self.bitmap_bloques = [False] * 128
        
        # Componentes del sistema
        self.gestor = GestorArchivos(self)
        self.visualizador = Visualizador(self)
        self.analizador = Analizador(self, self.gestor)
        
        self._mostrar_inicializacion()
    
    def _mostrar_inicializacion(self):
        """Muestra mensaje de inicialización"""
        print(f"\n{'='*100}")
        print("SISTEMA DE ARCHIVOS EXT - INICIALIZADO")
        print(f"{'='*100}")
        print(f"Configuración del sistema:")
        print(f"   → Bloques totales: {self.superbloque.total_bloques}")
        print(f"   → Tamaño de bloque: {self.superbloque.tamano_bloque} bytes (1 KB)")
        print(f"   → Inodos totales: {self.superbloque.total_inodos}")
        print(f"   → Capacidad total: {self.superbloque.total_bloques} KB")
        print(f"   → Punteros directos por inodo: 12")
        print(f"   → Punteros indirectos por inodo: 1 (256 punteros)")
        print(f"   → Tamaño máximo de archivo: 268 KB")
        print(f"{'='*100}")
