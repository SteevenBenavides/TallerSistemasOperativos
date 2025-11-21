# Analizador de métricas y limitaciones del sistema
# ============================================================================

from visualizador import Visualizador

class Analizador:
    """
    Analizador: Realiza análisis de rendimiento y limitaciones
    Similar a la clase Analyzer en Java
    """
    
    def __init__(self, sistema, gestor):
        self.sistema = sistema
        self.gestor = gestor
        self.historial_fragmentacion = []
    
    def snapshot(self, operacion_num):
        """Toma un snapshot del estado actual del sistema"""
        visualizador = Visualizador(self.sistema)
        
        archivos_activos = sum(1 for inodo in self.sistema.inodos if inodo.ocupado)
        bloques_ocupados = self.sistema.superbloque.total_bloques - self.sistema.superbloque.bloques_libres
        fragmentacion = visualizador._calcular_fragmentacion()
        
        print(f"\n{'█'*100}")
        print(f"SNAPSHOT #{len(self.historial_fragmentacion) + 1} - DESPUÉS DE OPERACIÓN #{operacion_num}")
        print(f"{'█'*100}")
        print(f"MÉTRICAS CLAVE:")
        print(f"   → Archivos activos: {archivos_activos}")
        print(f"   → Bloques ocupados: {bloques_ocupados}/{self.sistema.superbloque.total_bloques}")
        print(f"   → Fragmentación: {fragmentacion:.2f}%")
        print(f"   → Inodos libres: {self.sistema.superbloque.inodos_libres}")
        print(f"   → Bloques libres: {self.sistema.superbloque.bloques_libres}")
        print(f"{'█'*100}")
        
        # Guardar en historial
        snapshot_data = {
            'operacion': operacion_num,
            'archivos_activos': archivos_activos,
            'bloques_ocupados': bloques_ocupados,
            'fragmentacion': fragmentacion,
            'inodos_libres': self.sistema.superbloque.inodos_libres,
            'bloques_libres': self.sistema.superbloque.bloques_libres
        }
        self.historial_fragmentacion.append(snapshot_data)
        
        # Mostrar detalles
        visualizador.listar_archivos()
        visualizador.mostrar_estado_disco()
        
        return snapshot_data
    
    def mostrar_tabla_evolucion(self):
        """Muestra la tabla de evolución para el informe"""
        print(f"\n{'='*110}")
        print("TABLA DE EVOLUCIÓN DEL SISTEMA")
        print(f"{'='*110}")
        print(f"{'Snapshot':<10} {'Op#':<6} {'Archivos':<10} {'Bloques Ocup.':<15} {'Fragmentación%':<16} {'Inodos Lib.':<13} {'Bloques Lib.':<15}")
        print(f"{'-'*110}")
        
        for i, snap in enumerate(self.historial_fragmentacion, 1):
            print(f"{i:<10} {snap['operacion']:<6} {snap['archivos_activos']:<10} {snap['bloques_ocupados']:<15} {snap['fragmentacion']:<16.2f} {snap['inodos_libres']:<13} {snap['bloques_libres']:<15}")
        
        print(f"{'='*110}")
    
    def analisis_completo(self):
        """Realiza el análisis completo del punto 3.3"""
        print(f"\n\n{'='*100}")
        print("ANÁLISIS DE LIMITACIONES - PUNTO 3.3")
        print(f"{'='*100}")
        
        self._analisis_fragmentacion()
        self._analisis_eficiencia_busqueda()
        self._analisis_limitaciones_punteros()
        self._analisis_comparacion_ext4()
    
    def _analisis_fragmentacion(self):
        """Análisis A: Fragmentación Externa"""
        print(f"\n{'-'*100}")
        print("A) FRAGMENTACIÓN EXTERNA")
        print(f"{'-'*100}")
        
        print("\nEVOLUCIÓN DE LA FRAGMENTACIÓN:")
        print(f"{'Snapshot':<12} {'Operación':<12} {'Fragmentación%':<18} {'Archivos':<12} {'Bloques Ocupados':<18}")
        print(f"{'-'*100}")
        
        for i, snap in enumerate(self.historial_fragmentacion, 1):
            print(f"Snapshot {i:<4} Op {snap['operacion']:<8} {snap['fragmentacion']:<18.2f} {snap['archivos_activos']:<12} {snap['bloques_ocupados']:<18}")
        
        # Pico máximo
        max_frag = max(self.historial_fragmentacion, key=lambda x: x['fragmentacion'])
        print(f"\nPICO MÁXIMO: {max_frag['fragmentacion']:.2f}% en operación #{max_frag['operacion']}")
        
        print(f"\nEXPLICACIÓN:")
        print("   La fragmentación ocurre por la siguiente secuencia:")
        print("   1. Archivos contiguos se crean ocupando bloques consecutivos")
        print("   2. Al eliminar archivos intermedios se generan 'huecos'")
        print("   3. Los nuevos archivos no siempre llenan esos huecos exactamente")
        print("   4. Resultado: bloques libres dispersos = FRAGMENTACIÓN")
    
    def _analisis_eficiencia_busqueda(self):
        """Análisis B: Eficiencia de Búsqueda"""
        print(f"\n{'-'*100}")
        print("B) EFICIENCIA DE BÚSQUEDA")
        print(f"{'-'*100}")
        
        tiempo_promedio = self.gestor.obtener_tiempo_promedio_busqueda()
        print(f"\nTIEMPO PROMEDIO DE BÚSQUEDA: {tiempo_promedio:.6f} ms")
        
        print(f"\nCOMPARACIÓN CON ESQUEMA IDEAL:")
        print("   • Esquema actual (lineal): O(n) - recorre todos los bloques")
        print("   • Esquema ideal (contiguos): O(1) - acceso directo")
        
        print(f"\nPROPUESTA DE MEJORA:")
        print("   IMPLEMENTAR: Tabla de Bloques Libres con Stack")
        print("   → Mantener stack con índices de bloques libres")
        print("   → Asignación: pop() = O(1)")
        print("   → Liberación: push() = O(1)")
        print("   → Overhead de memoria: 128 × 4 bytes = 512 bytes")
    
    def _analisis_limitaciones_punteros(self):
        """Análisis C: Limitaciones del Esquema de Punteros"""
        print(f"\n{'-'*100}")
        print("C) LIMITACIONES DEL ESQUEMA DE PUNTEROS")
        print(f"{'-'*100}")
        
        # Calcular tamaño máximo
        print(f"\n📏 TAMAÑO MÁXIMO DE ARCHIVO:")
        print("   12 punteros directos    = 12 × 1 KB = 12 KB")
        print("   1 puntero indirecto     = 256 × 1 KB = 256 KB")
        print("   " + "─"*50)
        print("   TOTAL MÁXIMO           = 268 KB")
        
        # Contar archivos con indirecto
        archivos_con_indirecto = sum(1 for inodo in self.sistema.inodos 
                                     if inodo.ocupado and inodo.puntero_indirecto != -1)
        archivos_totales = sum(1 for inodo in self.sistema.inodos if inodo.ocupado)
        porcentaje = (archivos_con_indirecto / archivos_totales * 100) if archivos_totales > 0 else 0
        
        print(f"\nARCHIVOS CON PUNTERO INDIRECTO:")
        print(f"   → {archivos_con_indirecto} de {archivos_totales} archivos ({porcentaje:.1f}%)")
        
        print(f"\nARCHIVO DE 1 MB:")
        print("   → IMPOSIBLE de almacenar")
        print("   → Razón: 1024 KB > 268 KB (máximo soportado)")
        print("   → Solución: Puntero doblemente indirecto")
        print("     • Capacidad: 256 × 256 × 1 KB = 64 MB")
    
    def _analisis_comparacion_ext4(self):
        """Análisis D: Comparación con Ext4"""
        print(f"\n{'-'*100}")
        print("D) COMPARACIÓN CON EXT4 MODERNO")
        print(f"{'-'*100}")
        
        print(f"\n3 DIFERENCIAS PRINCIPALES:")
        
        print("\n1. EXTENTS vs PUNTEROS:")
        print("   • Simulación: Punteros individuales a cada bloque")
        print("   • Ext4: Extents (rangos contiguos)")
        print("   • Ventaja Ext4: Menos overhead de metadatos")
        
        print("\n2. JOURNAL:")
        print("   • Simulación: Sin journal, cambios inmediatos")
        print("   • Ext4: Journaling para consistencia")
        print("   • Ventaja Ext4: Recuperación tras fallos")
        
        print("\n3. ASIGNACIÓN:")
        print("   • Simulación: Búsqueda lineal simple")
        print("   • Ext4: Block groups + multiblock allocator")
        print("   • Ventaja Ext4: Minimiza fragmentación")
        
        print(f"\nOPTIMIZACIONES AUSENTES:")
        print("   ✓ Asignación retrasada")
        print("   ✓ Preasignación de bloques")
        print("   ✓ Soporte archivos grandes (hasta 16 TB)")
        print("   ✓ Índices en directorios (HTree)")
        print("   ✓ Checksums en metadatos")
        print("   ✓ Desfragmentación online")