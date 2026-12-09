# Especificaciones Técnicas — Lista de Tareas CLI en Python

## 1. Resumen del proyecto

Aplicación de línea de comandos (CLI) para la gestión de tareas pendientes, desarrollada en Python con la librería estándar. Los coordinadores operativos podrán registrar, consultar y eliminar tareas, así como persistir los datos en un archivo CSV para mantener la información entre sesiones.

---

## 2. Requisitos funcionales

| ID | Función | Descripción |
|---|---|---|
| **RF-01** | `add_one_task(title)` | Agrega una nueva tarea con estado `pendiente` y fecha de creación automática. |
| **RF-02** | `print_list()` | Muestra todas las tareas numeradas con su estado y fecha de creación. |
| **RF-03** | `delete_task(number_to_delete)` | Elimina una tarea por posición. **No permite eliminar tareas en estado "en progreso".** |
| **RF-04** | `save_todos()` | Guarda la lista actual de tareas en `todos.csv` con las columnas `title,status,created_at`. |
| **RF-05** | `load_todos()` | Lee `todos.csv` y reconstruye la lista. Migra automáticamente el formato antiguo (1 columna) al nuevo. |
| **RF-06** | `change_status(number, new_status)` | Cambia el estado de una tarea a `pendiente`, `en progreso` o `completada`. |
| **RF-07** | `filter_by_status(status)` | Muestra solo las tareas que coinciden con el estado indicado. |
| **RF-08** | Menú interactivo CLI | Bucle principal con menú numérico de 8 opciones, carga de tareas de ejemplo y confirmación de guardado al salir si hay cambios pendientes. |

---

## 3. Menú de interacción (CLI)

La aplicación mostrará un menú interactivo con el siguiente formato:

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

- Tras cada operación, el menú se volverá a mostrar.
- La aplicación finaliza solo cuando el usuario selecciona la opción **8. Salir**.
- Se validará que la opción ingresada sea un número entre 1 y 8.
- Si la opción no es válida, se mostrará un mensaje de error y se volverá al menú.

---

## 4. Flujo de uso esperado

1. Al iniciar, la aplicación **carga automáticamente** las tareas desde `todos.csv` (si existe y es válido).
2. El usuario ve el menú principal y puede elegir una operación.
3. Si selecciona **Agregar tarea**, se le solicita el título y se añade a la lista con estado `pendiente` y fecha actual.
4. Si selecciona **Mostrar tareas**, se imprime la lista numerada con estado y fecha de creación.
5. Si selecciona **Eliminar tarea**, se le solicita el número de la tarea. **No se permite eliminar tareas en estado "en progreso".**
6. Si selecciona **Guardar tareas**, se persiste la lista actual en `todos.csv` con las 3 columnas.
7. Si selecciona **Cargar tareas de ejemplo**, agrega 10 tareas de ejemplo a la lista; si está vacía, la inicializa con esos ejemplos.
8. Si selecciona **Cambiar estado**, se solicita el número de tarea y el nuevo estado (`pendiente`, `en progreso`, `completada`).
9. Si selecciona **Filtrar por estado**, se solicita un estado y se muestran solo las tareas que coinciden.
10. Si selecciona **Salir** con cambios sin guardar, puede guardarlos (`S`) o descartarlos (`N`). Una respuesta distinta vuelve al menú. Sin cambios pendientes, termina directamente. No se guarda automáticamente sin confirmación.

---

## 5. Persistencia de datos

| Aspecto | Especificación |
|---|---|
| **Archivo** | `todos.csv` en el directorio raíz del proyecto |
| **Ruta** | Se resuelve de forma consistente usando `pathlib`, independientemente del directorio desde el que se ejecute el programa |
| **Formato CSV** | Tres columnas: `title`, `status`, `created_at`. Cada fila representa una tarea |
| **Ejemplo** | `title,status,created_at\nComprar suministros,pendiente,07-12-2026 10:30\nRevisar informes,en progreso,07-12-2026 09:15` |
| **Módulo** | `csv` de la librería estándar de Python |

---

## 6. Manejo de errores

| Escenario | Comportamiento esperado |
|---|---|
| Opción de menú inválida | Mostrar mensaje de error indicando que la opción no es válida y volver al menú |
| Número de tarea inválido al eliminar | Mostrar mensaje de error indicando que la posición no existe |
| Intentar eliminar tarea "en progreso" | Mostrar: "No se puede eliminar una tarea en progreso. Cámbiela a 'completada' primero." |
| Estado inválido al cambiar estado o filtrar | Mostrar mensaje indicando los estados válidos: `pendiente`, `en progreso`, `completada` |
| `todos.csv` no existe al iniciar o al cargar | Iniciar con lista vacía e informar al usuario |
| `todos.csv` está vacío | Informar que no hay tareas guardadas |
| `todos.csv` tiene formato antiguo (1 columna) | Migrar automáticamente asignando estado `pendiente` y fecha genérica |
| `todos.csv` tiene formato incorrecto | Informar del problema y no cargar datos parciales |
| Entrada no numérica donde se espera un número | Mostrar mensaje de error y solicitar nuevamente el dato |
| Salir con cambios sin guardar | Preguntar si se guardan (`S`) o se descartan (`N`); con otra respuesta, regresar al menú |

---

## 7. Estructura del proyecto

```
/workspaces/Gustavo-tellez-Todo-List-Con-Python/
├── main.py              # Archivo principal (punto de entrada de la aplicación)
├── todos.csv            # Archivo de persistencia (se crea al guardar por primera vez)
├── PROJECT_CONTEXT.md   # Contexto inicial del proyecto
├── spec.md              # Especificaciones técnicas (este archivo)
├── plan.md              # Plan de implementación
├── tasks.md             # Desglose de tareas
└── README.md            # Descripción del proyecto
```

---

## 8. Restricciones técnicas

- Implementado exclusivamente con **Python 3** y su **librería estándar**.
- **Sin dependencias externas.**
- Interfaz exclusivamente por **línea de comandos**.
- Las funciones obligatorias que deben implementarse:
  - `add_one_task(title)`
  - `print_list()`
  - `delete_task(number_to_delete)`
  - `change_status(number, new_status)`
  - `filter_by_status(status)`
  - `save_todos()`
  - `load_todos()`

---

## 9. Estructura de datos

Cada tarea se representa como un diccionario con las siguientes claves:

| Clave | Tipo | Descripción |
|---|---|---|
| `title` | str | Título descriptivo de la tarea |
| `status` | str | Estado actual: `pendiente`, `en progreso` o `completada` |
| `created_at` | str | Fecha y hora de creación (formato `DD-MM-AAAA HH:MM`) |

Estados válidos:

- `pendiente` — Tarea creada, aún no iniciada (valor por defecto).
- `en progreso` — Alguien está trabajando en ella.
- `completada` — Tarea finalizada.

---

## 10. Funciones del núcleo (API interna)

### `add_one_task(title)`

- **Parámetros:** `title` (str) — título de la tarea.
- **Comportamiento:** Agrega una nueva tarea con estado `pendiente` y fecha/hora actual automática, con formato `DD-MM-AAAA HH:MM`.
- **Salida:** No retorna valor. La tarea queda registrada en la lista interna.

### `print_list()`

- **Parámetros:** Ninguno.
- **Comportamiento:** Recorre la lista de tareas y muestra cada una precedida de su posición numérica (empezando en 1), incluyendo estado y fecha de creación.
- **Salida:** Imprime en consola. No retorna valor.

### `delete_task(number_to_delete)`

- **Parámetros:** `number_to_delete` (int) — número de posición de la tarea a eliminar.
- **Comportamiento:** Elimina la tarea en la posición indicada (1-indexed). Las posiciones se reajustan automáticamente.
- **Restricción:** **No permite eliminar tareas en estado `"en progreso"`.** Muestra un mensaje indicando que debe cambiarse a `"completada"` primero.
- **Errores:** Si `number_to_delete` está fuera del rango válido, muestra un mensaje de error.
- **Salida:** No retorna valor.

### `change_status(number, new_status)`

- **Parámetros:** `number` (int) — número de posición de la tarea. `new_status` (str) — nuevo estado (`pendiente`, `en progreso` o `completada`).
- **Comportamiento:** Cambia el estado de la tarea en la posición indicada al nuevo estado.
- **Errores:** Si `number` está fuera de rango o `new_status` no es un estado válido, muestra un mensaje de error.
- **Salida:** No retorna valor. Imprime confirmación en consola.

### `filter_by_status(status)`

- **Parámetros:** `status` (str) — estado por el que filtrar (`pendiente`, `en progreso` o `completada`).
- **Comportamiento:** Muestra solo las tareas cuyo estado coincide con el indicado, numeradas en orden.
- **Errores:** Si no hay tareas con ese estado, muestra un mensaje informativo.
- **Salida:** Imprime en consola. No retorna valor.

### `save_todos()`

- **Parámetros:** Ninguno.
- **Comportamiento:** Abre `todos.csv` en modo escritura y guarda todas las tareas actuales con las columnas `title,status,created_at` usando el módulo `csv`.
- **Salida:** No retorna valor. Imprime confirmación en consola.

### `load_todos()`

- **Parámetros:** Ninguno.
- **Comportamiento:** Intenta abrir `todos.csv` en modo lectura. Si existe y tiene formato válido (3 columnas), reconstruye la lista de tareas en memoria. Si el archivo tiene el formato antiguo (1 columna), migra automáticamente asignando estado `pendiente` y fecha genérica. Si no existe, inicializa la lista vacía.
- **Errores:** Si el archivo tiene formato incorrecto, informa del error y no carga datos parciales.
- **Salida:** No retorna valor. Imprime resultado en consola.

---

## 11. Funcionalidades fuera del alcance (para esta versión)

- Edición del título de una tarea existente (debe eliminarse y crearse de nuevo).
- Identificador único (ID) para las tareas.
- Interfaz gráfica o web.
- Dependencias externas.
- Guardado automático al salir.
- Categorías, etiquetas o prioridades adicionales.
- Ordenación por fecha o estado.
