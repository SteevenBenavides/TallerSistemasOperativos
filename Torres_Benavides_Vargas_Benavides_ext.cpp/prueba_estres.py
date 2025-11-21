# Ejecuta la prueba de estrés de 100 operaciones
# ============================================================================

import random
import time

class PruebaEstres:
    """
    PruebaEstres: Ejecuta las 100 operaciones del punto 3.2
    Similar a la clase StressTest en Java
    """
    
    def __init__(self, sistema):
        self.sistema = sistema
        self.archivos_creados = []
        self.operacion_num = 0
    
    def ejecutar(self):
        """Ejecuta la prueba completa de 100 operaciones"""
        print(f"\n{'>'*100}")
        print("INICIANDO PRUEBA DE ESTRÉS - 100 OPERACIONES")
        print(f"{'>'*100}")
        print(f"{'>'*100}\n")
        
        time.sleep(2)
        
        self._fase1_crear_5kb()
        
        self._fase2_crear_10kb()
        
        time.sleep(3)
        self.sistema.analizador.snapshot(20)
        
        self._fase3_eliminar_1()
        
        self._fase4_crear_3kb()
        
        self._fase5_eliminar_2()
        
        time.sleep(3)
        self.sistema.analizador.snapshot(40)
        
        self._fase6_crear_8kb()
        
        self._fase7_eliminar_3()
        
        self._fase8_crear_2kb()
        
        time.sleep(3)
        self.sistema.analizador.snapshot(60)
        
        self._fase9_eliminar_aleatorios()
        
        time.sleep(3)
        self.sistema.analizador.snapshot(80)
        
        self._fase10_crear_variables()
        
        time.sleep(3)
        self.sistema.analizador.snapshot(100)
        
        print(f"\n{'>'*100}")
        print("PRUEBA DE ESTRÉS COMPLETADA - 100 OPERACIONES EJECUTADAS")
        print(f"{'>'*100}")
    
    def _fase1_crear_5kb(self):
        """Fase 1: Crear archivo_01 a archivo_10 (5 KB c/u)"""
        print(f"\n{'='*100}")
        print("FASE 1: Operaciones 1-10 - Creando archivos de 5 KB")
        print(f"{'='*100}")
        
        for i in range(1, 11):
            self.operacion_num += 1
            nombre = f"archivo_{i:02d}"
            self.sistema.gestor.crear_archivo(nombre, 5, silencioso=True)
            self.archivos_creados.append(nombre)
            print(f"✓ Op {self.operacion_num}: {nombre} creado", end="  ")
            if i % 5 == 0:
                print()
        
        print(f"\n{'='*100}")
        print(f"FASE 1 COMPLETADA - {self.operacion_num} operaciones ejecutadas")
        print(f"{'='*100}")
    
    def _fase2_crear_10kb(self):
        """Fase 2: Crear archivo_11 a archivo_20 (10 KB c/u)"""
        print(f"\n{'='*100}")
        print("FASE 2: Operaciones 11-20 - Creando archivos de 10 KB")
        print(f"{'='*100}")
        
        for i in range(11, 21):
            self.operacion_num += 1
            nombre = f"archivo_{i:02d}"
            self.sistema.gestor.crear_archivo(nombre, 10, silencioso=True)
            self.archivos_creados.append(nombre)
            print(f"✓ Op {self.operacion_num}: {nombre} creado", end="  ")
            if (i-10) % 5 == 0:
                print()
        
        print(f"\n{'='*100}")
        print(f"FASE 2 COMPLETADA - {self.operacion_num} operaciones ejecutadas")
        print(f"{'='*100}")
    
    def _fase3_eliminar_1(self):
        """Fase 3: Eliminar archivo_02, 05, 08, 12, 15"""
        print(f"\n{'='*100}")
        print("FASE 3: Operaciones 21-25 - Eliminando archivos seleccionados")
        print(f"{'='*100}")
        
        eliminar = ["archivo_02", "archivo_05", "archivo_08", "archivo_12", "archivo_15"]
        for nombre in eliminar:
            self.operacion_num += 1
            self.sistema.gestor.eliminar_archivo(nombre, silencioso=True)
            self.archivos_creados.remove(nombre)
            print(f"✓ Op {self.operacion_num}: {nombre} eliminado")
        
        print(f"\n{'='*100}")
        print(f"FASE 3 COMPLETADA - {self.operacion_num} operaciones ejecutadas")
        print(f"{'='*100}")
    
    def _fase4_crear_3kb(self):
        """Fase 4: Crear archivo_21 a archivo_30 (3 KB c/u)"""
        print(f"\n{'='*100}")
        print("FASE 4: Operaciones 26-35 - Creando archivos de 3 KB")
        print(f"{'='*100}")
        
        for i in range(21, 31):
            self.operacion_num += 1
            nombre = f"archivo_{i:02d}"
            self.sistema.gestor.crear_archivo(nombre, 3, silencioso=True)
            self.archivos_creados.append(nombre)
            print(f"✓ Op {self.operacion_num}: {nombre} creado", end="  ")
            if (i-20) % 5 == 0:
                print()
        
        print(f"\n{'='*100}")
        print(f"FASE 4 COMPLETADA - {self.operacion_num} operaciones ejecutadas")
        print(f"{'='*100}")
    
    def _fase5_eliminar_2(self):
        """Fase 5: Eliminar archivo_03, 07, 11, 18, 22"""
        print(f"\n{'='*100}")
        print("FASE 5: Operaciones 36-40 - Eliminando archivos seleccionados")
        print(f"{'='*100}")
        
        eliminar = ["archivo_03", "archivo_07", "archivo_11", "archivo_18", "archivo_22"]
        for nombre in eliminar:
            self.operacion_num += 1
            if nombre in self.archivos_creados:
                self.sistema.gestor.eliminar_archivo(nombre, silencioso=True)
                self.archivos_creados.remove(nombre)
                print(f"✓ Op {self.operacion_num}: {nombre} eliminado")
        
        print(f"\n{'='*100}")
        print(f"FASE 5 COMPLETADA - {self.operacion_num} operaciones ejecutadas")
        print(f"{'='*100}")
    
    def _fase6_crear_8kb(self):
        """Fase 6: Crear archivo_31 a archivo_40 (8 KB c/u)"""
        print(f"\n{'='*100}")
        print("FASE 6: Operaciones 41-50 - Creando archivos de 8 KB")
        print(f"{'='*100}")
        
        for i in range(31, 41):
            self.operacion_num += 1
            nombre = f"archivo_{i:02d}"
            self.sistema.gestor.crear_archivo(nombre, 8, silencioso=True)
            self.archivos_creados.append(nombre)
            print(f"✓ Op {self.operacion_num}: {nombre} creado", end="  ")
            if (i-30) % 5 == 0:
                print()
        
        print(f"\n{'='*100}")
        print(f"FASE 6 COMPLETADA - {self.operacion_num} operaciones ejecutadas")
        print(f"{'='*100}")
    
    def _fase7_eliminar_3(self):
        """Fase 7: Eliminar archivo_01, 06, 13, 25, 32"""
        print(f"\n{'='*100}")
        print("FASE 7: Operaciones 51-55 - Eliminando archivos seleccionados")
        print(f"{'='*100}")
        
        eliminar = ["archivo_01", "archivo_06", "archivo_13", "archivo_25", "archivo_32"]
        for nombre in eliminar:
            self.operacion_num += 1
            if nombre in self.archivos_creados:
                self.sistema.gestor.eliminar_archivo(nombre, silencioso=True)
                self.archivos_creados.remove(nombre)
                print(f"✓ Op {self.operacion_num}: {nombre} eliminado")
        
        print(f"\n{'='*100}")
        print(f"FASE 7 COMPLETADA - {self.operacion_num} operaciones ejecutadas")
        print(f"{'='*100}")
    
    def _fase8_crear_2kb(self):
        """Fase 8: Crear archivo_41 a archivo_55 (2 KB c/u)"""
        print(f"\n{'='*100}")
        print("FASE 8: Operaciones 56-70 - Creando archivos de 2 KB")
        print(f"{'='*100}")
        
        for i in range(41, 56):
            self.operacion_num += 1
            nombre = f"archivo_{i:02d}"
            self.sistema.gestor.crear_archivo(nombre, 2, silencioso=True)
            self.archivos_creados.append(nombre)
            print(f"✓ Op {self.operacion_num}: {nombre} creado", end="  ")
            if (i-40) % 5 == 0:
                print()
        
        print(f"\n{'='*100}")
        print(f"FASE 8 COMPLETADA - {self.operacion_num} operaciones ejecutadas")
        print(f"{'='*100}")
    
    def _fase9_eliminar_aleatorios(self):
        """Fase 9: Eliminar 10 archivos aleatorios"""
        print(f"\n{'='*100}")
        print("FASE 9: Operaciones 71-80 - Eliminando 10 archivos aleatorios")
        print(f"{'='*100}")
        
        random.seed(42)
        archivos_a_eliminar = random.sample(self.archivos_creados, min(10, len(self.archivos_creados)))
        
        for nombre in archivos_a_eliminar:
            self.operacion_num += 1
            self.sistema.gestor.eliminar_archivo(nombre, silencioso=True)
            self.archivos_creados.remove(nombre)
            print(f"✓ Op {self.operacion_num}: {nombre} eliminado")
        
        print(f"\n{'='*100}")
        print(f"FASE 9 COMPLETADA - {self.operacion_num} operaciones ejecutadas")
        print(f"{'='*100}")
    
    def _fase10_crear_variables(self):
        """Fase 10: Crear archivo_56 a archivo_75 (tamaños variables 1-15 KB)"""
        print(f"\n{'='*100}")
        print("FASE 10: Operaciones 81-100 - Creando archivos con tamaños variables")
        print(f"{'='*100}")
        
        random.seed(42)
        for i in range(56, 76):
            self.operacion_num += 1
            nombre = f"archivo_{i:02d}"
            tamano = random.randint(1, 15)
            self.sistema.gestor.crear_archivo(nombre, tamano, silencioso=True)
            self.archivos_creados.append(nombre)
            print(f"✓ Op {self.operacion_num}: {nombre} ({tamano} KB) creado", end="  ")
            if (i-55) % 5 == 0:
                print()
        
        print(f"\n{'='*100}")
        print(f"FASE 10 COMPLETADA - {self.operacion_num} operaciones ejecutadas")
        print(f"{'='*100}")