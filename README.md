# 📋 Gestor de Tareas CLI (Python)

Aplicación de línea de comandos para la gestión de tareas pendientes, desarrollada en Python con la librería estándar.

Ideal para coordinadores operativos que necesitan registrar, consultar, filtrar y gestionar tareas directamente desde la terminal, con persistencia en un archivo CSV.

---

## ✨ Funcionalidades

| Operación | Descripción |
|---|---|
| **Agregar tarea** | Registra una nueva tarea con título, estado `pendiente` y fecha de creación |
| **Mostrar tareas** | Lista todas las tareas numeradas con su estado y fecha de creación |
| **Eliminar tarea** | Elimina una tarea por su número (bloqueado si está `en progreso`) |
| **Cambiar estado** | Cambia el estado de una tarea a `pendiente`, `en progreso` o `completada` |
| **Filtrar por estado** | Muestra solo las tareas que coinciden con un estado indicado |
| **Cargar ejemplos** | Carga 10 tareas de ejemplo; si ya hay tareas, las agrega a la lista existente |
| **Guardar tareas** | Persiste la lista actual en un archivo `todos.csv` (3 columnas) |
| **Carga inicial** | Al iniciar, recupera automáticamente las tareas guardadas en `todos.csv` |
| **Confirmación al salir** | Si hay cambios sin guardar, permite guardarlos o descartarlos antes de salir |
| **Estados disponibles** | `pendiente` (por defecto), `en progreso`, `completada` |

---

## 📋 Requisitos

- **Python 3.x** (librería estándar)
- Sin dependencias externas

---

## 🚀 Cómo usar

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd Gustavo-tellez-Todo-List-Con-Python
```

### 2. Ejecutar la aplicación

```bash
python main.py
```

### 3. Navegar por el menú

Al iniciar, la aplicación carga automáticamente las tareas guardadas y muestra un menú interactivo:

```
=== GESTOR DE TAREAS ===
1. Agregar tarea
2. Mostrar tareas
3. Eliminar tarea
4. Guardar tareas
5. Cargar tareas de ejemplo
6. Cambiar estado
7. Filtrar por estado
8. Salir
Seleccione una opción:
```

Escriba el número de la opción deseada y presione **Enter**.

---

## 🖭️ Flujo de trabajo típico

1. **Inicio** — La aplicación carga las tareas guardadas automáticamente.
2. **Agregar** — Seleccione la opción `1` e ingrese el título de la tarea (se crea como `pendiente`).
3. **Consultar** — Seleccione la opción `2` para ver la lista completa con estado y fecha.
4. **Trabajar** — Seleccione la opción `6` para cambiar una tarea a `en progreso` y luego a `completada`.
5. **Filtrar** — Seleccione la opción `7` para ver solo tareas de un estado específico.
6. **Ejemplos** — Seleccione la opción `5` para cargar 10 tareas de ejemplo. Si la lista ya contiene tareas, los ejemplos se agregan.
7. **Eliminar** — Cuando una tarea esté `completada`, seleccione la opción `3` e ingrese su número.
8. **Guardar y salir** — Seleccione la opción `4` para guardar en cualquier momento. Al elegir `8`, si hay cambios sin guardar, puede guardarlos (`S`) o descartarlos (`N`).

---

## 📁 Estructura del proyecto

```
├── main.py              # Punto de entrada de la aplicación
├── todos.csv            # Archivo de persistencia CSV (3 columnas)
├── spec.md              # Especificaciones técnicas
├── plan.md              # Plan de implementación
├── tasks.md             # Desglose de tareas
├── PROJECT_CONTEXT.md   # Contexto inicial del proyecto
└── README.md            # Este archivo
```

---

## 🛡️ Manejo de errores

| Escenario | Respuesta |
|---|---|
| Opción de menú inválida | Muestra "Opción no válida. Intente de nuevo." |
| Título vacío al agregar | Muestra "Error: el título no puede estar vacío." |
| Número no válido al eliminar | Muestra "Error: debe ingresar un número." |
| Tarea inexistente al eliminar | Muestra "Error: no existe una tarea con ese número." |
| Eliminar tarea `en progreso` | Muestra mensaje de bloqueo y no la elimina |
| Salir con cambios sin guardar | Solicita confirmación para guardar (`S`) o descartar (`N`); otra respuesta vuelve al menú |
| Estado no válido al cambiar/filtrar | Muestra "Estado no válido. Use: pendiente, en progreso, completada." |
| `todos.csv` no existe | Informa y continúa con lista vacía |
| `todos.csv` vacío | Informa y continúa con lista vacía |
| `todos.csv` con formato incorrecto | Informa del error y no carga datos parciales |
| `todos.csv` formato antiguo (1 columna) | Migra automáticamente asignando estado `pendiente` |

---

## 🔧 API de funciones (para desarrolladores)

| Función | Descripción |
|---|---|
| `add_one_task(title)` | Agrega una tarea a la lista en memoria con estado `pendiente` y fecha actual |
| `print_list()` | Muestra las tareas numeradas con `[estado] (fecha)` |
| `delete_task(number_to_delete)` | Elimina una tarea por su número; bloquea si está `en progreso` |
| `change_status(number, new_status)` | Cambia el estado de una tarea a `pendiente`, `en progreso` o `completada` |
| `filter_by_status(status)` | Muestra solo tareas que coinciden con el estado indicado |
| `save_todos()` | Guarda la lista en `todos.csv` (3 columnas: title, status, created_at) |
| `load_todos()` | Carga la lista desde `todos.csv` (migra formato antiguo automáticamente); se invoca al iniciar |

---

## 📝 Notas

- El archivo `todos.csv` se guarda en el mismo directorio que `main.py`.
- No se necesita instalar nada adicional; todo funciona con la librería estándar de Python.
- Cada tarea es un diccionario con `title`, `status` y `created_at`. La fecha se muestra como `DD-MM-YYYY HH:MM`.
- Los estados válidos son: `pendiente`, `en progreso`, `completada`.
- Las tareas en estado `en progreso` no se pueden eliminar; deben cambiarse a `completada` primero.
- El formato antiguo de CSV (1 columna) se migra automáticamente al cargar.