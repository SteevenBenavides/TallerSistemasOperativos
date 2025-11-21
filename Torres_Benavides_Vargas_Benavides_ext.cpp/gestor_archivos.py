# Gestor principal de operaciones sobre archivos
# ============================================================================

import time
from datetime import datetime

class GestorArchivos:
    """
    GestorArchivos: Maneja las operaciones CRUD sobre archivos
    Similar a la clase FileManager en Java
    """
    
    def __init__(self, sistema):
        self.sistema = sistema
        self.tiempo_busqueda = []
    
    def crear_archivo(self, nombre, tamano_kb, silencioso=False):
        """
        Crea un archivo en el sistema de archivos
        Retorna: True si exitoso, False si falla
        """
        if not silencioso:
            print(f"\n{'='*70}")
            print(f"[CREAR ARCHIVO] {nombre} ({tamano_kb} KB)")
            print(f"{'='*70}")
        
        # 1. Verificar que no exista
        for inodo in self.sistema.inodos:
            if inodo.ocupado and inodo.nombre == nombre:
                if not silencioso:
                    print(f"ERROR: Ya existe un archivo llamado '{nombre}'")
                return False
        
        # 2. Calcular bloques necesarios
        tamano_bytes = tamano_kb * 1024
        bloques_necesarios = (tamano_bytes + 1023) // 1024
        
        if not silencioso:
            print(f"→ Tamaño solicitado: {tamano_kb} KB ({tamano_bytes} bytes)")
            print(f"→ Bloques necesarios: {bloques_necesarios}")
        
        # 3. Verificar recursos disponibles
        if self.sistema.superbloque.inodos_libres == 0:
            if not silencioso:
                print(f"ERROR: No hay inodos disponibles")
            return False
        
        necesita_indirecto = bloques_necesarios > 12
        bloques_totales = bloques_necesarios + (1 if necesita_indirecto else 0)
        
        if self.sistema.superbloque.bloques_libres < bloques_totales:
            if not silencioso:
                print(f"ERROR: No hay suficientes bloques (necesita {bloques_totales}, disponibles {self.sistema.superbloque.bloques_libres})")
            return False
        
        # 4. Buscar inodo libre
        inodo_idx = self._buscar_inodo_libre()
        if inodo_idx == -1:
            if not silencioso:
                print(f"ERROR: No se encontró inodo libre")
            return False
        
        # 5. MEDIR TIEMPO - Buscar bloques libres
        inicio = time.perf_counter()
        bloques_asignados = self._buscar_bloques_libres(bloques_necesarios)
        fin = time.perf_counter()
        tiempo_ms = (fin - inicio) * 1000
        self.tiempo_busqueda.append(tiempo_ms)
        
        if len(bloques_asignados) < bloques_necesarios:
            if not silencioso:
                print(f"ERROR: No se pudieron asignar todos los bloques")
            return False
        
        # 6. Configurar el inodo
        inodo = self.sistema.inodos[inodo_idx]
        inodo.ocupado = True
        inodo.nombre = nombre
        inodo.tamano = tamano_bytes
        inodo.bloques_usados = bloques_necesarios
        inodo.fecha_creacion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # 7. Asignar punteros directos
        for i in range(min(12, bloques_necesarios)):
            bloque_idx = bloques_asignados[i]
            inodo.punteros_directos[i] = bloque_idx
            self.sistema.bloques[bloque_idx].ocupado = True
            self.sistema.bitmap_bloques[bloque_idx] = True
        
        # 8. Asignar puntero indirecto si es necesario
        if necesita_indirecto:
            bloque_indirecto_idx = self._buscar_bloques_libres(1)[0]
            inodo.puntero_indirecto = bloque_indirecto_idx
            
            bloque_indirecto = self.sistema.bloques[bloque_indirecto_idx]
            bloque_indirecto.ocupado = True
            bloque_indirecto.es_indirecto = True
            self.sistema.bitmap_bloques[bloque_indirecto_idx] = True
            
            for i in range(12, bloques_necesarios):
                bloque_idx = bloques_asignados[i]
                bloque_indirecto.punteros[i - 12] = bloque_idx
                self.sistema.bloques[bloque_idx].ocupado = True
                self.sistema.bitmap_bloques[bloque_idx] = True
            
            inodo.bloques_usados = bloques_necesarios + 1
        
        # 9. Actualizar bitmaps y superbloque
        self.sistema.bitmap_inodos[inodo_idx] = True
        self.sistema.superbloque.inodos_libres -= 1
        self.sistema.superbloque.bloques_libres -= bloques_totales
        
        if not silencioso:
            print(f"ÉXITO: Archivo creado")
            print(f"→ Inodo asignado: #{inodo_idx}")
            print(f"→ Bloques usados: {inodo.bloques_usados}")
            print(f"→ Usa puntero indirecto: {'SÍ' if necesita_indirecto else 'NO'}")
            print(f"→ Tiempo de búsqueda: {tiempo_ms:.4f} ms")
            print(f"→ Fecha: {inodo.fecha_creacion}")
        
        return True
    
    def eliminar_archivo(self, nombre, silencioso=False):
        """
        Elimina un archivo y libera sus recursos
        Retorna: True si exitoso, False si falla
        """
        if not silencioso:
            print(f"\n{'='*70}")
            print(f"[ELIMINAR ARCHIVO] {nombre}")
            print(f"{'='*70}")
        
        # 1. Buscar el archivo
        inodo_idx = -1
        for i, inodo in enumerate(self.sistema.inodos):
            if inodo.ocupado and inodo.nombre == nombre:
                inodo_idx = i
                break
        
        if inodo_idx == -1:
            if not silencioso:
                print(f"ERROR: No existe el archivo '{nombre}'")
            return False
        
        inodo = self.sistema.inodos[inodo_idx]
        bloques_liberados = 0
        
        if not silencioso:
            print(f"→ Archivo encontrado en inodo #{inodo_idx}")
            print(f"→ Tamaño: {inodo.tamano/1024:.1f} KB")
            print(f"→ Bloques a liberar: {inodo.bloques_usados}")
        
        # 2. Liberar punteros directos
        for i in range(12):
            if inodo.punteros_directos[i] != -1:
                bloque_idx = inodo.punteros_directos[i]
                self.sistema.bloques[bloque_idx].ocupado = False
                self.sistema.bitmap_bloques[bloque_idx] = False
                bloques_liberados += 1
                inodo.punteros_directos[i] = -1
        
        # 3. Liberar puntero indirecto
        if inodo.puntero_indirecto != -1:
            bloque_indirecto_idx = inodo.puntero_indirecto
            bloque_indirecto = self.sistema.bloques[bloque_indirecto_idx]
            
            for i in range(256):
                if bloque_indirecto.punteros[i] != -1:
                    bloque_idx = bloque_indirecto.punteros[i]
                    self.sistema.bloques[bloque_idx].ocupado = False
                    self.sistema.bitmap_bloques[bloque_idx] = False
                    bloques_liberados += 1
                    bloque_indirecto.punteros[i] = -1
            
            self.sistema.bloques[bloque_indirecto_idx].ocupado = False
            self.sistema.bloques[bloque_indirecto_idx].es_indirecto = False
            self.sistema.bitmap_bloques[bloque_indirecto_idx] = False
            bloques_liberados += 1
            inodo.puntero_indirecto = -1
        
        # 4. Liberar el inodo
        inodo.ocupado = False
        inodo.nombre = ""
        inodo.tamano = 0
        inodo.bloques_usados = 0
        self.sistema.bitmap_inodos[inodo_idx] = False
        
        # 5. Actualizar superbloque
        self.sistema.superbloque.inodos_libres += 1
        self.sistema.superbloque.bloques_libres += bloques_liberados
        
        if not silencioso:
            print(f"ÉXITO: Archivo eliminado")
            print(f"→ Bloques liberados: {bloques_liberados}")
            print(f"→ Inodos libres ahora: {self.sistema.superbloque.inodos_libres}")
            print(f"→ Bloques libres ahora: {self.sistema.superbloque.bloques_libres}")
        
        return True
    
    def _buscar_inodo_libre(self):
        """Busca el primer inodo libre"""
        for i, ocupado in enumerate(self.sistema.bitmap_inodos):
            if not ocupado:
                return i
        return -1
    
    def _buscar_bloques_libres(self, cantidad):
        """Busca bloques libres en el bitmap"""
        bloques = []
        for i, ocupado in enumerate(self.sistema.bitmap_bloques):
            if not ocupado:
                bloques.append(i)
                if len(bloques) == cantidad:
                    break
        return bloques
    
    def obtener_tiempo_promedio_busqueda(self):
        """Calcula el tiempo promedio de búsqueda"""
        if not self.tiempo_busqueda:
            return 0.0
        return sum(self.tiempo_busqueda) / len(self.tiempo_busqueda)
