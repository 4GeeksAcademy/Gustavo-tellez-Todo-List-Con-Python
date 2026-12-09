"""Aplicación CLI de gestión de tareas pendientes."""

import csv
from datetime import datetime
from pathlib import Path

# Lista global para almacenar las tareas en memoria
# Cada tarea es un diccionario: {"title": str, "status": str, "created_at": str}
todos = []

# Ruta base: directorio donde está este script
BASE_DIR = Path(__file__).resolve().parent
TODOS_CSV = BASE_DIR / "todos.csv"

# Estados válidos
ESTADOS_VALIDOS = ("pendiente", "en progreso", "completada")

# Flag para rastrear cambios no guardados
hay_cambios_no_guardados = False

# Tareas de ejemplo precargadas
TAREAS_EJEMPLO = [
    {"title": "Comprar suministros de oficina",         "status": "pendiente",    "created_at": "01-12-2026 09:30"},
    {"title": "Revisar informe mensual de ventas",      "status": "en progreso",  "created_at": "01-12-2026 10:00"},
    {"title": "Preparar presentación del equipo",       "status": "pendiente",    "created_at": "02-12-2026 08:15"},
    {"title": "Enviar correo a proveedores",            "status": "completada",   "created_at": "02-12-2026 11:45"},
    {"title": "Actualizar base de datos de clientes",   "status": "pendiente",    "created_at": "03-12-2026 14:00"},
    {"title": "Planificar reunión de planificación semanal", "status": "en progreso", "created_at": "04-12-2026 09:00"},
    {"title": "Diseñar nuevo logo de la empresa",       "status": "completada",   "created_at": "04-12-2026 16:30"},
    {"title": "Realizar copia de seguridad del servidor","status": "pendiente",    "created_at": "05-12-2026 12:00"},
    {"title": "Redactar documentación técnica del proyecto","status": "en progreso","created_at": "06-12-2026 10:20"},
    {"title": "Organizar la base de código del repositorio","status": "pendiente", "created_at": "07-12-2026 08:00"},
]


def add_one_task(title):
    """Agrega una nueva tarea a la lista en memoria.

    La tarea se crea con estado 'pendiente' y la fecha/hora actual.

    Args:
        title: Título de la tarea a agregar.
    """
    global hay_cambios_no_guardados

    if title and title.strip():
        ahora = datetime.now().strftime("%d-%m-%Y %H:%M")
        tarea = {
            "title": title.strip(),
            "status": "pendiente",
            "created_at": ahora
        }
        todos.append(tarea)
        hay_cambios_no_guardados = True


def print_list():
    """Muestra todas las tareas creadas numeradas con estado y fecha."""
    if not todos:
        print("No hay tareas creadas.")
    else:
        for idx, tarea in enumerate(todos, start=1):
            print(f"{idx}. {tarea['title']} [{tarea['status']}] ({tarea['created_at']})")


def delete_task(number_to_delete):
    """Elimina una tarea por su número de posición.

    No permite eliminar tareas en estado 'en progreso'.

    Args:
        number_to_delete: Número de posición de la tarea a eliminar (1-indexed).
    """
    global hay_cambios_no_guardados

    if not todos:
        print("No hay tareas para eliminar.")
        return

    if number_to_delete < 1 or number_to_delete > len(todos):
        print("Error: no existe una tarea con ese número.")
        return

    tarea = todos[number_to_delete - 1]

    if tarea["status"] == "en progreso":
        print("No se puede eliminar una tarea en progreso. "
              "Cámbiela a 'completada' primero.")
        return

    eliminada = todos.pop(number_to_delete - 1)
    hay_cambios_no_guardados = True
    print(f"Tarea eliminada: {eliminada['title']}")


def change_status(number, new_status):
    """Cambia el estado de una tarea.

    Args:
        number: Número de posición de la tarea (1-indexed).
        new_status: Nuevo estado ('pendiente', 'en progreso' o 'completada').
    """
    global hay_cambios_no_guardados

    if not todos:
        print("No hay tareas creadas.")
        return

    if number < 1 or number > len(todos):
        print("Error: no existe una tarea con ese número.")
        return

    if new_status not in ESTADOS_VALIDOS:
        print("Estado no válido. Use: pendiente, en progreso, completada.")
        return

    tarea = todos[number - 1]
    tarea["status"] = new_status
    hay_cambios_no_guardados = True
    print(f"Estado actualizado: '{tarea['title']}' ahora está '{new_status}'.")


def filter_by_status(status):
    """Muestra solo las tareas que coinciden con el estado indicado.

    Args:
        status: Estado por el que filtrar.
    """
    if status not in ESTADOS_VALIDOS:
        print("Estado no válido. Use: pendiente, en progreso, completada.")
        return

    filtradas = [t for t in todos if t["status"] == status]

    if not filtradas:
        print(f"No hay tareas en estado '{status}'.")
    else:
        for idx, tarea in enumerate(filtradas, start=1):
            print(f"{idx}. {tarea['title']} [{tarea['status']}] ({tarea['created_at']})")


def save_todos():
    """Guarda las tareas actuales en el archivo todos.csv.

    Formato: title,status,created_at
    """
    global hay_cambios_no_guardados

    with open(TODOS_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["title", "status", "created_at"])
        for tarea in todos:
            writer.writerow([tarea["title"], tarea["status"], tarea["created_at"]])
    hay_cambios_no_guardados = False
    print("Tareas guardadas correctamente.")


def load_todos():
    """Carga las tareas desde el archivo todos.csv.

    Si el archivo tiene el formato antiguo (1 columna: 'title'),
    migra automáticamente asignando estado 'pendiente' y fecha genérica.
    """
    global todos, hay_cambios_no_guardados

    if not TODOS_CSV.exists():
        print("No se encontró el archivo todos.csv. Se inicia con lista vacía.")
        todos = []
        hay_cambios_no_guardados = False
        return

    if TODOS_CSV.stat().st_size == 0:
        print("El archivo todos.csv está vacío.")
        todos = []
        hay_cambios_no_guardados = False
        return

    try:
        with open(TODOS_CSV, "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) < 1:
            print("El archivo todos.csv está vacío.")
            todos = []
            hay_cambios_no_guardados = False
            return

        header = rows[0]
        data_rows = rows[1:]

        # --- Formato nuevo (3 columnas) ---
        if header == ["title", "status", "created_at"]:
            loaded = []
            for row in data_rows:
                if len(row) != 3:
                    print("Error: el archivo todos.csv tiene un formato incorrecto. "
                          "No se cargaron datos.")
                    todos = []
                    hay_cambios_no_guardados = False
                    return
                loaded.append({
                    "title": row[0],
                    "status": row[1],
                    "created_at": row[2]
                })

            todos = loaded
            hay_cambios_no_guardados = False
            if todos:
                print(f"Se cargaron {len(todos)} tarea(s) desde todos.csv.")
            else:
                print("El archivo todos.csv está vacío.")

        # --- Formato antiguo (1 columna: "title") ---
        elif header == ["title"]:
            loaded = []
            for row in data_rows:
                if len(row) != 1:
                    print("Error: el archivo todos.csv tiene un formato incorrecto. "
                          "No se cargaron datos.")
                    todos = []
                    hay_cambios_no_guardados = False
                    return
                loaded.append({
                    "title": row[0],
                    "status": "pendiente",
                    "created_at": "fecha desconocida"
                })

            todos = loaded
            hay_cambios_no_guardados = False
            if todos:
                print(f"Se cargaron {len(todos)} tarea(s) desde todos.csv "
                      f"(formato antiguo migrado).")
            else:
                print("El archivo todos.csv está vacío.")

        else:
            print("Error: el archivo todos.csv no tiene el formato esperado.")
            todos = []
            hay_cambios_no_guardados = False

    except (csv.Error, OSError) as e:
        print(f"Error al leer el archivo todos.csv: {e}")
        todos = []
        hay_cambios_no_guardados = False


def main():
    """Función principal de la aplicación."""
    # Carga automática al iniciar
    load_todos()

    while True:
        print("\n=== GESTOR DE TAREAS ===")
        print("1. Agregar tarea")
        print("2. Mostrar tareas")
        print("3. Eliminar tarea")
        print("4. Guardar tareas")
        print("5. Cargar tareas de ejemplo")
        print("6. Cambiar estado")
        print("7. Filtrar por estado")
        print("8. Salir")

        opcion = input("Seleccione una opción: ").strip()

        # --- Opción 1: Agregar tarea ---
        if opcion == "1":
            title = input("Ingrese el título de la tarea: ").strip()
            if title:
                add_one_task(title)
                print(f"Tarea agregada: {title}")
            else:
                print("Error: el título no puede estar vacío.")

        # --- Opción 2: Mostrar tareas ---
        elif opcion == "2":
            print_list()

        # --- Opción 3: Eliminar tarea ---
        elif opcion == "3":
            if not todos:
                print("No hay tareas para eliminar.")
            else:
                try:
                    num = int(input("Ingrese el número de la tarea a eliminar: ").strip())
                    delete_task(num)
                except ValueError:
                    print("Error: debe ingresar un número.")

        # --- Opción 4: Guardar tareas ---
        elif opcion == "4":
            save_todos()

        # --- Opción 5: Cargar tareas de ejemplo ---
        elif opcion == "5":
            global hay_cambios_no_guardados
            if not todos:
                todos.clear()
                for t in TAREAS_EJEMPLO:
                    todos.append(dict(t))
                print("Se cargaron las 10 tareas de ejemplo.")
            else:
                for t in TAREAS_EJEMPLO:
                    todos.append(dict(t))
                print("Se agregaron las 10 tareas de ejemplo a las existentes.")
            hay_cambios_no_guardados = True

        # --- Opción 6: Cambiar estado ---
        elif opcion == "6":
            if not todos:
                print("No hay tareas creadas.")
            else:
                try:
                    num = int(input("Ingrese el número de la tarea: ").strip())
                except ValueError:
                    print("Error: debe ingresar un número.")
                    continue

                print("Seleccione el nuevo estado:")
                print("1. Pendiente")
                print("2. En Progreso")
                print("3. Completada")
                est_opcion = input("Opción: ").strip()

                mapa_estados = {"1": "pendiente", "2": "en progreso", "3": "completada"}
                estado = mapa_estados.get(est_opcion)
                if estado is None:
                    print("Opción de estado no válida.")
                    continue

                change_status(num, estado)

        # --- Opción 7: Filtrar por estado ---
        elif opcion == "7":
            print("Seleccione el estado por el que filtrar:")
            print("1. Pendiente")
            print("2. En Progreso")
            print("3. Completada")
            est_opcion = input("Opción: ").strip()

            mapa_estados = {"1": "pendiente", "2": "en progreso", "3": "completada"}
            estado = mapa_estados.get(est_opcion)
            if estado is None:
                print("Opción de estado no válida.")
                continue

            filter_by_status(estado)

        # --- Opción 8: Salir ---
        elif opcion == "8":
            if hay_cambios_no_guardados:
                print("Antes de salir ¿Quieres guardar las tareas creadas?")
                print("S. Sí")
                print("N. No")
                resp = input("Opción: ").strip().upper()
                if resp == "S":
                    save_todos()
                elif resp == "N":
                    print("Las tareas no se guardaron.")
                else:
                    print("Opción no válida. Volviendo al menú.")
                    continue
            print("¡Hasta luego!")
            break

        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()
