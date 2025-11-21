# Clase para visualizar el estado del sistema
# ============================================================================

class Visualizador:
    """
    Visualizador: Muestra información del sistema de archivos
    Similar a la clase Visualizer en Java
    """
    
    def __init__(self, sistema):
        self.sistema = sistema
    
    def listar_archivos(self):
        """Lista todos los archivos del sistema"""
        print(f"\n{'='*100}")
        print("LISTA DE ARCHIVOS")
        print(f"{'='*100}")
        
        archivos = [(i, inodo) for i, inodo in enumerate(self.sistema.inodos) if inodo.ocupado]
        
        if not archivos:
            print("  No hay archivos en el sistema")
            print(f"{'='*100}")
            return 0
        
        # Cabecera de la tabla
        print(f"{'ID':<6} {'Nombre':<20} {'Tamaño(KB)':<12} {'Bloques':<10} {'Indirecto':<12} {'Fecha Creación':<22}")
        print(f"{'-'*100}")
        
        # Datos de archivos
        for inodo_idx, inodo in archivos:
            tamano_kb = inodo.tamano / 1024
            usa_indirecto = "SÍ" if inodo.puntero_indirecto != -1 else "NO"
            print(f"{inodo_idx:<6} {inodo.nombre:<20} {tamano_kb:<12.2f} {inodo.bloques_usados:<10} {usa_indirecto:<12} {inodo.fecha_creacion:<22}")
        
        print(f"{'='*100}")
        print(f" Total de archivos: {len(archivos)}")
        print(f"{'='*100}")
        
        return len(archivos)
    
    def mostrar_estado_disco(self):
        """Muestra el estado completo del disco"""
        print(f"\n{'='*100}")
        print("ESTADO DEL DISCO")
        print(f"{'='*100}")
        
        bloques_ocupados = self.sistema.superbloque.total_bloques - self.sistema.superbloque.bloques_libres
        inodos_ocupados = self.sistema.superbloque.total_inodos - self.sistema.superbloque.inodos_libres
        
        print(f" BLOQUES:")
        print(f"   → Ocupados: {bloques_ocupados}/{self.sistema.superbloque.total_bloques}")
        print(f"   → Libres: {self.sistema.superbloque.bloques_libres}")
        print(f"   → Porcentaje usado: {(bloques_ocupados/self.sistema.superbloque.total_bloques)*100:.1f}%")
        
        print(f"\n INODOS:")
        print(f"   → Ocupados: {inodos_ocupados}/{self.sistema.superbloque.total_inodos}")
        print(f"   → Libres: {self.sistema.superbloque.inodos_libres}")
        print(f"   → Porcentaje usado: {(inodos_ocupados/self.sistema.superbloque.total_inodos)*100:.1f}%")
        
        fragmentacion = self._calcular_fragmentacion()
        print(f"\nFRAGMENTACIÓN: {fragmentacion:.2f}%")
        
        # Mapa visual
        print(f"\n  MAPA DE BLOQUES:")
        print("   Leyenda: [X]=Ocupado  [ ]=Libre  [I]=Indirecto")
        print()
        
        bloques_por_linea = 16
        for i in range(0, len(self.sistema.bloques), bloques_por_linea):
            # Números de bloque
            numeros = "   " + " ".join(f"{j:3d}" for j in range(i, min(i + bloques_por_linea, len(self.sistema.bloques))))
            print(numeros)
            
            # Estados
            estados = "   "
            for j in range(i, min(i + bloques_por_linea, len(self.sistema.bloques))):
                if self.sistema.bloques[j].ocupado:
                    estados += "[I] " if self.sistema.bloques[j].es_indirecto else "[X] "
                else:
                    estados += "[ ] "
            print(estados)
            print()
        
        print(f"{'='*100}")
    
    def _calcular_fragmentacion(self):
        """Calcula el porcentaje de fragmentación"""
        huecos = 0
        en_hueco = False
        
        for i in range(len(self.sistema.bloques)):
            if self.sistema.bitmap_bloques[i]:
                en_hueco = False
            else:
                if i > 0 and self.sistema.bitmap_bloques[i-1]:
                    if not en_hueco:
                        huecos += 1
                        en_hueco = True
        
        return (huecos / self.sistema.superbloque.total_bloques) * 100 if self.sistema.superbloque.total_bloques > 0 else 0.0
    
    def calcular_fragmentacion(self):
        """Calcula y muestra fragmentación"""
        fragmentacion = self._calcular_fragmentacion()
        
        print(f"\n{'='*100}")
        print("CÁLCULO DE FRAGMENTACIÓN")
        print(f"{'='*100}")
        
        # Contar huecos
        huecos = 0
        en_hueco = False
        for i in range(len(self.sistema.bloques)):
            if self.sistema.bitmap_bloques[i]:
                en_hueco = False
            else:
                if i > 0 and self.sistema.bitmap_bloques[i-1]:
                    if not en_hueco:
                        huecos += 1
                        en_hueco = True
        
        print(f"→ Total de bloques: {self.sistema.superbloque.total_bloques}")
        print(f"→ Bloques ocupados: {self.sistema.superbloque.total_bloques - self.sistema.superbloque.bloques_libres}")
        print(f"→ Huecos detectados: {huecos}")
        print(f"→ Fórmula: (Huecos / Total_Bloques) × 100")
        print(f"→ Cálculo: ({huecos} / {self.sistema.superbloque.total_bloques}) × 100")
        print(f"→ Fragmentación: {fragmentacion:.2f}%")
        print(f"{'='*100}")
        
        return fragmentacion
