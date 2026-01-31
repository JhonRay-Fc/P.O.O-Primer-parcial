import os
import subprocess


def mostrar_codigo(ruta_script):
    """
    Mostrar el contenido de un script antes de ejecutarlo.
    """
    ruta_script_absoluta = os.path.abspath(ruta_script)
    try:
        with open(ruta_script_absoluta, 'r') as archivo:
            print(f"\n--- Código de {ruta_script} ---\n")
            print(archivo.read())
            return True
    except FileNotFoundError:
        print(" Archivo no encontrado.")
        return False
    except Exception as e:
        print(f" Error al leer el archivo: {e}")
        return False


def ejecutar_codigo(ruta_script):
    """
    Ejecuta el script seleccionado en una nueva ventana de terminal.
    Maneja la compatibilidad entre Windows y Unix/Linux/Mac.
    """
    try:
        if os.name == 'nt':  # Windows
            subprocess.Popen(['cmd', '/k', 'python', ruta_script])
        else:  # Linux / Mac
            subprocess.Popen(['xterm', '-hold', '-e', 'python3', ruta_script])
    except Exception as e:
        print(f" Error al ejecutar el código: {e}")


def mostrar_menu():
    """
    Menú principal dinámico que lista las semanas del curso.
    """
    ruta_base = os.path.dirname(__file__)

    opciones = {
        '1': 'Semana 1',
        '2': 'Semana 2',
        '3': 'Semana 3',
        '4': 'Semana 4',
        '5': 'Semana 5',
        '6': 'Semana 6',
        '7': 'Semana 7',
        '8': 'Semana 8'
    }

    while True:
        # --- ENCABEZADO ---
        # Ayuda la claridad del proyecto
        print("\n*************************************")
        print("* SEGUNDO SEMESTRE - PRIMER PARCIAL *")
        print("*************************************")

        print("\n    MENU PRINCIPAL - TAREAS POO    ")

        for key in opciones:
            print(f"{key} - {opciones[key]}")
        print("0 - Salir")

        eleccion = input("Elige una semana o '0' para salir: ")

        if eleccion == '0':
            print("Saliendo del programa...")
            break
        elif eleccion in opciones:
            # Verifica que la carpeta realmente exista antes de intentar abrirla
            ruta_carpeta = os.path.join(ruta_base, opciones[eleccion])
            if os.path.exists(ruta_carpeta):
                mostrar_sub_menu(ruta_carpeta)
            else:
                print(f"Advertencia: La carpeta '{opciones[eleccion]}' no existe. Créala primero.")
        else:
            print("Opción no válida. Intenta de nuevo.")


def mostrar_sub_menu(ruta_unidad):
    """
    Muestra los subdirectorios o scripts dentro de una carpeta seleccionada.
    """
    sub_carpetas = [f.name for f in os.scandir(ruta_unidad) if f.is_dir()]

    if not sub_carpetas:
        mostrar_scripts(ruta_unidad)
        return

    while True:
        print(f"\n--- Submenú: {os.path.basename(ruta_unidad)} ---")
        for i, carpeta in enumerate(sub_carpetas, start=1):
            print(f"{i} - {carpeta}")
        print("0 - Regresar al menú principal")

        eleccion = input("Elige una subcarpeta o '0' para regresar: ")

        if eleccion == '0':
            break

        try:
            indice = int(eleccion) - 1
            if 0 <= indice < len(sub_carpetas):
                mostrar_scripts(os.path.join(ruta_unidad, sub_carpetas[indice]))
            else:
                print("Opción fuera de rango.")
        except ValueError:
            print("Entrada no válida.")


def mostrar_scripts(ruta_sub_carpeta):
    """
    Lista y permite ejecutar los archivos Python (.py) en la carpeta.
    """
    scripts = [f.name for f in os.scandir(ruta_sub_carpeta) if f.is_file() and f.name.endswith('.py')]

    if not scripts:
        print("No se encontraron scripts .py en esta carpeta.")
        return

    while True:
        print(f"\n--- Scripts en {os.path.basename(ruta_sub_carpeta)} ---")
        for i, script in enumerate(scripts, start=1):
            print(f"{i} - {script}")
        print("0 - Regresar")
        print("9 - Ir al menú principal")

        eleccion = input("Elige un script: ")

        if eleccion == '0':
            break
        elif eleccion == '9':
            # Truco para regresar hasta el menú principal (usando una excepción simple o flag sería más limpio, pero esto funciona)
            return

        try:
            indice = int(eleccion) - 1
            if 0 <= indice < len(scripts):
                ruta_script = os.path.join(ruta_sub_carpeta, scripts[indice])
                if mostrar_codigo(ruta_script):
                    ejecutar = input("¿Ejecutar script? (1: Sí, 0: No): ")
                    if ejecutar == '1':
                        ejecutar_codigo(ruta_script)
            else:
                print("Opción fuera de rango.")
        except ValueError:
            print("Entrada no válida.")


if __name__ == "__main__":
    mostrar_menu()