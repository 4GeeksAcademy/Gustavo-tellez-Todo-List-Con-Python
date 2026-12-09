# Desglose de Tareas — Lista de Tareas CLI en Python (v3)

## Estado actual

La implementación de T-01 a T-11 está presente en `main.py`; sus casillas describen criterios y no certifican una prueba funcional. La prueba manual de T-12 sigue pendiente. El menú carga tareas de ejemplo en la opción 5 y pregunta si se guardan los cambios al salir.

---

## T-01: Crear estructura inicial de `main.py`

**Fase:** 1 — Migración a estructura de diccionarios

**Objetivo:**
Crear el archivo `main.py` con el esqueleto del programa e imports necesarios.

**Criterios de aceptación:**
- [ ] El archivo `main.py` existe en la raíz del proyecto.
- [ ] Contiene los imports: `import csv`, `from pathlib import Path`, `from datetime import datetime`.
- [ ] Contiene la lista global `todos = []`.
- [ ] Contiene variables `BASE_DIR` y `TODOS_CSV` con `Path(__file__).resolve().parent`.
- [ ] Contiene función `main()` vacía y bloque `if __name__ == "__main__": main()`.
- [ ] Se puede ejecutar `python main.py` sin errores.

**Archivos afectados:**
- `main.py` (creación/reescritura)

---

## T-02: Implementar `add_one_task(title)` con estado y fecha

**Fase:** 1 — Migración a estructura de diccionarios

**Objetivo:**
Implementar la función que agrega tareas como diccionarios con `title`, `status` y `created_at`.

**Criterios de aceptación:**
- [ ] `add_one_task("Mi tarea")` agrega un diccionario con `title`, `status: "pendiente"` y fecha con formato `DD-MM-AAAA HH:MM`.
- [ ] El estado por defecto es `"pendiente"`.
- [ ] La fecha se genera automáticamente con `datetime.now().strftime("%d-%m-%Y %H:%M")`.
- [ ] Se pueden agregar múltiples tareas y todas se conservan en orden.
- [ ] Los títulos vacíos o compuestos solo por espacios no se agregan.

**Archivos afectados:**
- `main.py` (modificación)

---

## T-03: Actualizar `print_list()` para mostrar estado y fecha

**Fase:** 1 — Migración a estructura de diccionarios

**Objetivo:**
Actualizar la función para que muestre el título, estado y fecha de creación de cada tarea.

**Criterios de aceptación:**
- [ ] Si la lista está vacía, muestra: "No hay tareas creadas."
- [ ] Si hay tareas, las muestra con el formato:
      ```
      1. Comprar suministros [pendiente] (07-12-2026 10:30)
      2. Revisar informes [en progreso] (07-12-2026 09:15)
      ```
- [ ] La numeración empieza en 1 y es consecutiva.

**Archivos afectados:**
- `main.py` (modificación)

---

## T-04: Actualizar `delete_task(number_to_delete)` con bloqueo de "en progreso"

**Fase:** 1 — Migración a estructura de diccionarios

**Objetivo:**
Actualizar la función para que **no permita eliminar** tareas en estado `"en progreso"`.

**Criterios de aceptación:**
- [ ] `delete_task(1)` elimina la primera tarea de la lista si su estado NO es "en progreso".
- [ ] Si la tarea está "en progreso", muestra: "No se puede eliminar una tarea en progreso. Cámbiela a 'completada' primero."
- [ ] Las tareas "pendiente" y "completada" SÍ se pueden eliminar.
- [ ] Si el número está fuera del rango válido, muestra: "Error: no existe una tarea con ese número."
- [ ] Si la lista está vacía, muestra un mensaje adecuado.
- [ ] Las posiciones se reajustan automáticamente después de eliminar.

**Archivos afectados:**
- `main.py` (modificación)

---

## T-05: Actualizar `save_todos()` para 3 columnas

**Fase:** 2 — Persistencia CSV (nuevo formato)

**Objetivo:**
Actualizar la función para que guarde las tres columnas: `title`, `status`, `created_at`.

**Criterios de aceptación:**
- [ ] Crea (o sobrescribe) el archivo `todos.csv` en el directorio raíz.
- [ ] La primera línea es `title,status,created_at`.
- [ ] Cada tarea se guarda en una fila con sus 3 campos.
- [ ] Si la lista está vacía, guarda solo la cabecera.
- [ ] Muestra: "Tareas guardadas correctamente."

**Archivos afectados:**
- `main.py` (modificación)

---

## T-06: Actualizar `load_todos()` con migración automática

**Fase:** 2 — Persistencia CSV (nuevo formato)

**Objetivo:**
Actualizar la función para que lea 3 columnas y detecte/migre el formato antiguo (1 columna).

**Criterios de aceptación:**
- [ ] Si el archivo tiene 3 columnas (`title,status,created_at`), reconstruye la lista de diccionarios.
- [ ] Si el archivo tiene 1 columna (formato antiguo, solo `title`), migra automáticamente asignando `status: "pendiente"` y `created_at: "fecha desconocida"`.
- [ ] Si el archivo no existe, muestra: "No se encontró el archivo todos.csv. Se inicia con lista vacía."
- [ ] Si el archivo está vacío (solo cabecera o completamente vacío), muestra: "El archivo todos.csv está vacío."
- [ ] Si el archivo tiene formato incorrecto (columnas que no son 1 ni 3, falta cabecera), muestra error y no carga datos.
- [ ] La función puede llamarse múltiples veces; cada llamada sobrescribe la lista.

**Archivos afectados:**
- `main.py` (modificación)

---

## T-07: Resolver ruta del archivo con `pathlib`

**Fase:** 2 — Persistencia CSV (nuevo formato)

**Objetivo:**
Garantizar que `todos.csv` se resuelva siempre en el directorio raíz del proyecto.

**Criterios de aceptación:**
- [ ] Se usa `Path(__file__).resolve().parent` para obtener el directorio donde está `main.py`.
- [ ] `save_todos()` y `load_todos()` usan `TODOS_CSV` con esa ruta.
- [ ] La aplicación funciona correctamente al ejecutarse desde cualquier directorio.

**Archivos afectados:**
- `main.py` (modificación)

---

## T-08: Implementar `change_status(number, new_status)`

**Fase:** 3 — Nuevas funcionalidades (estados y filtros)

**Objetivo:**
Implementar la función que permite cambiar el estado de una tarea.

**Criterios de aceptación:**
- [ ] `change_status(1, "en progreso")` cambia el estado de la tarea 1 a `"en progreso"`.
- [ ] Los estados válidos son: `"pendiente"`, `"en progreso"`, `"completada"`.
- [ ] Si el estado no es válido, muestra: "Estado no válido. Use: pendiente, en progreso, completada."
- [ ] Si el número está fuera de rango, muestra: "Error: no existe una tarea con ese número."
- [ ] Muestra confirmación del cambio: "Estado actualizado: 'Comprar suministros' ahora está 'en progreso'."

**Archivos afectados:**
- `main.py` (modificación)

---

## T-09: Implementar `filter_by_status(status)`

**Fase:** 3 — Nuevas funcionalidades (estados y filtros)

**Objetivo:**
Implementar la función que muestra solo las tareas que coinciden con un estado dado.

**Criterios de aceptación:**
- [ ] `filter_by_status("pendiente")` muestra solo las tareas en estado `"pendiente"`, numeradas en orden.
- [ ] Si no hay tareas con ese estado, muestra: "No hay tareas en estado 'pendiente'."
- [ ] Si el estado no es válido, muestra: "Estado no válido. Use: pendiente, en progreso, completada."
- [ ] El formato de cada tarea es el mismo que en `print_list()`.

**Archivos afectados:**
- `main.py` (modificación)

---

## T-10: Implementar carga automática al inicio

**Fase:** 4 — Menú actualizado y ensamblado final

**Objetivo:**
Al ejecutar la aplicación, que intente cargar automáticamente las tareas guardadas.

**Criterios de aceptación:**
- [ ] Dentro de `main()`, antes del menú, se llama a `load_todos()`.
- [ ] Se muestra un mensaje indicando el resultado de la carga.
- [ ] La opción 5 carga tareas de ejemplo; la carga desde CSV se realiza al iniciar.

**Archivos afectados:**
- `main.py` (modificación)

---

## T-11: Actualizar el menú a 8 opciones

**Fase:** 4 — Menú actualizado y ensamblado final

**Objetivo:**
Actualizar el menú para incluir las nuevas opciones "Cambiar estado" y "Filtrar por estado".

**Criterios de aceptación:**
- [ ] Muestra el menú con este formato exacto:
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
- [ ] Valida que la opción sea un número entre 1 y 8.
- [ ] Cada opción ejecuta la función correspondiente:
  - Opción 1 → solicita título y llama a `add_one_task(title)`
  - Opción 2 → llama a `print_list()`
  - Opción 3 → solicita número y llama a `delete_task(number)`
  - Opción 4 → llama a `save_todos()`
      - Opción 5 → carga 10 tareas de ejemplo; las agrega a las existentes si ya hay tareas
  - Opción 6 → solicita número y nuevo estado, llama a `change_status(numero, estado)`
  - Opción 7 → solicita estado, llama a `filter_by_status(estado)`
      - Opción 8 → si hay cambios sin guardar, pregunta si se guardan (`S`) o se descartan (`N`); otra respuesta vuelve al menú. Después muestra "¡Hasta luego!"
- [ ] Valida que la entrada numérica en opciones 3 y 6 sea un entero válido.
- [ ] Después de cada operación (excepto Salir), el menú se vuelve a mostrar.

**Archivos afectados:**
- `main.py` (modificación)

---

## T-12: Prueba funcional completa

**Fase:** 4 — Menú actualizado y ensamblado final

**Estado:** Pendiente de ejecución manual.

**Objetivo:**
Verificar que todas las funcionalidades trabajan correctamente de principio a fin, incluida la carga de ejemplos y la confirmación al salir con cambios sin guardar.

**Criterios de aceptación:**
- [ ] El programa inicia y carga/notifica el estado del archivo CSV.
- [ ] Agregar tarea asigna estado `"pendiente"` y fecha automática.
- [ ] Mostrar tareas muestra título, estado y fecha.
- [ ] Eliminar tarea "pendiente" funciona correctamente.
- [ ] Eliminar tarea "en progreso" se bloquea con mensaje claro.
- [ ] Eliminar tarea "completada" funciona correctamente.
- [ ] Cambiar estado funciona con los 3 valores válidos y rechaza valores inválidos.
- [ ] Filtrar por estado muestra solo las tareas del estado indicado.
- [ ] Guardar conserva los 3 campos y la carga inicial recupera las tareas guardadas.
- [ ] La opción 5 agrega las 10 tareas de ejemplo sin reemplazar las existentes.
- [ ] Al salir con cambios pendientes, guardar (`S`) conserva los datos y descartar (`N`) no los guarda.
- [ ] Migración de CSV antiguo (1 columna) funciona automáticamente.
- [ ] Entradas inválidas en menú y operaciones muestran errores apropiados.
- [ ] El programa termina limpiamente al seleccionar Salir.

**Archivos afectados:**
- Ninguno (ejecución y verificación manual)
