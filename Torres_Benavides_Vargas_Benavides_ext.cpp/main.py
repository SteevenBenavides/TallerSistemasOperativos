# Programa principal con menú interactivo
# ============================================================================

import time
from sistema_archivos import SistemaArchivosExt
from prueba_estres import PruebaEstres

def mostrar_menu():
    """Muestra el menú principal"""
    print(f"\n{'='*100}")
    print("MENÚ PRINCIPAL - SISTEMA DE ARCHIVOS EXT")
    print(f"{'='*100}")
    print("1. DEMOSTRACIÓN BÁSICA (Punto 3.1)")
    print("2.  PRUEBA DE ESTRÉS (Puntos 3.2 y 3.3)")
    print("3.  MOSTRAR TABLA DE EVOLUCIÓN")
    print("4.  ANÁLISIS COMPLETO DE LIMITACIONES (Punto 3.3)")
    print("5.  SALIR")
    print(f"{'='*100}")


def demostracion_basica(sistema):
    """Ejecuta la demostración básica del punto 3.1"""
    print(f"\n{'*'*100}")
    print("DEMOSTRACIÓN BÁSICA - PUNTO 3.1")
    print(f"{'*'*100}")
    print("Esta demostración muestra las 5 funciones básicas...")
    print(f"{'*'*100}\n")
    
    time.sleep(2)
    
    # 1. CREAR ARCHIVOS
    print(f"\n{'▶'*50}")
    print("FUNCIÓN 1: CREAR ARCHIVO")
    print(f"{'▶'*50}")
    input("\nPresiona ENTER para crear archivos de prueba...")
    
    sistema.gestor.crear_archivo("documento.txt", 5)
    time.sleep(1)
    input("\nPresiona ENTER para continuar...")
    
    sistema.gestor.crear_archivo("imagen.jpg", 10)
    time.sleep(1)
    
    sistema.gestor.crear_archivo("video.mp4", 15)
    time.sleep(1)
    input("\nPresiona ENTER para continuar...")
    
    # 2. LISTAR ARCHIVOS
    print(f"\n{'▶'*50}")
    print("FUNCIÓN 2: LISTAR ARCHIVOS")
    print(f"{'▶'*50}")
    input("\nPresiona ENTER para listar archivos...")
    
    sistema.visualizador.listar_archivos()
    input("\nPresiona ENTER para continuar...")
    
    # 3. MOSTRAR ESTADO DEL DISCO
    print(f"\n{'▶'*50}")
    print("FUNCIÓN 3: MOSTRAR ESTADO DEL DISCO")
    print(f"{'▶'*50}")
    input("\nPresiona ENTER para mostrar estado del disco...")
    
    sistema.visualizador.mostrar_estado_disco()
    input("\nPresiona ENTER para continuar...")
    
    # 4. CALCULAR FRAGMENTACIÓN
    print(f"\n{'▶'*50}")
    print("FUNCIÓN 4: CALCULAR FRAGMENTACIÓN")
    print(f"{'▶'*50}")
    input("\nPresiona ENTER para calcular fragmentación...")
    
    sistema.visualizador.calcular_fragmentacion()
    input("\nPresiona ENTER para continuar...")
    
    # 5. ELIMINAR ARCHIVO
    print(f"\n{'▶'*50}")
    print("FUNCIÓN 5: ELIMINAR ARCHIVO")
    print(f"{'▶'*50}")
    input("\nPresiona ENTER para eliminar un archivo...")
    
    sistema.gestor.eliminar_archivo("imagen.jpg")
    time.sleep(1)
    input("\nPresiona ENTER para continuar...")
    
    # Estado final
    sistema.visualizador.listar_archivos()
    sistema.visualizador.mostrar_estado_disco()
    
    print(f"\n{'*'*100}")
    print("DEMOSTRACIÓN BÁSICA COMPLETADA")
    print(f"{'*'*100}")
    input("\nPresiona ENTER para volver al menú...")


def main():
    """Función principal del programa"""
    print(f"\n{'*'*100}")
    print("*" + " "*98 + "*")
    print("*" + " "*30 + "SISTEMA DE ARCHIVOS EXT" + " "*45 + "*")
    print("*" + " "*25 + "Taller de Sistemas Operativos" + " "*44 + "*")
    print("*" + " "*20 + "Puntos 3.1, 3.2 y 3.3 - Implementación Completa" + " "*32 + "*")
    print("*" + " "*98 + "*")
    print("*"*100)
    
    time.sleep(2)
    
    # Crear sistema de archivos
    sistema = SistemaArchivosExt()
    
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una opción (1-5): ").strip()
        
        if opcion == "1":
            demostracion_basica(sistema)
        
        elif opcion == "2":
            print("\nIMPORTANTE: La prueba de estrés tomará varios minutos.")
            confirmar = input("\n¿Deseas continuar? (s/n): ").strip().lower()
            
            if confirmar == 's':
                prueba = PruebaEstres(sistema)
                prueba.ejecutar()
            else:
                print("Prueba cancelada")
        
        elif opcion == "3":
            if not sistema.analizador.historial_fragmentacion:
                print("\nDebes ejecutar la prueba de estrés primero (Opción 2)")
            else:
                input("\nPresiona ENTER para mostrar la tabla...")
                sistema.analizador.mostrar_tabla_evolucion()
                input("\nPresiona ENTER para continuar...")
        elif opcion == "4":
            if not sistema.analizador.historial_fragmentacion:
                print("\nDebes ejecutar la prueba de estrés primero (Opción 2)")
            else:
                input("\nPresiona ENTER para iniciar el análisis...")
                sistema.analizador.analisis_completo()
                input("\nPresiona ENTER para continuar...")
        
        elif opcion == "5":
            print(f"\n{'='*100}")
            print("Adios :)")
            print(f"{'='*100}\n")
            break
        
        else:
            print("\nOpción inválida. Por favor selecciona 1-5")


if __name__ == "__main__":
    main()