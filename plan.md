# Plan de Implementación — Lista de Tareas CLI en Python (v3)

## Estado actual

El núcleo de tareas, la persistencia CSV, los estados y el menú están implementados. La opción 5 carga tareas de ejemplo y la salida solicita confirmación cuando hay cambios sin guardar. La prueba funcional manual final continúa pendiente (ver T-12 en `tasks.md`).

## Estrategia general

Construiremos la aplicación en **4 fases**, empezando por el núcleo de datos con la nueva estructura de diccionarios, luego la persistencia con el nuevo formato CSV, después las nuevas funcionalidades (estados y filtros) y finalmente el menú actualizado.

---

## Fase 1: Migración a estructura de diccionarios

| #  | Tarea                                              | Descripción                                                       | Depende de |
|----|----------------------------------------------------|-------------------------------------------------------------------|------------|
| 1  | Crear `main.py` con estructura inicial             | Archivo Python con función `main()` y bloque `if __name__ == "__main__"` | —          |
| 2  | Cambiar `todos` a lista de diccionarios            | Cada tarea será `{"title": ..., "status": "pendiente", "created_at": ...}` | Tarea 1    |
| 3  | Actualizar `add_one_task(title)`                   | Asignar `status="pendiente"` y `created_at` con `datetime.now()`  | Tarea 2    |
| 4  | Actualizar `print_list()`                          | Mostrar título, estado y fecha de creación                        | Tarea 3    |
| 5  | Actualizar `delete_task(number_to_delete)`         | Bloquear eliminación si la tarea está `"en progreso"`             | Tarea 4    |

## Fase 2: Persistencia CSV (nuevo formato)

| #  | Tarea                                   | Descripción                                                                | Depende de |
|----|-----------------------------------------|----------------------------------------------------------------------------|------------|
| 6  | Actualizar `save_todos()`               | Escribir `todos.csv` con columnas `title,status,created_at`                | Tarea 3    |
| 7  | Actualizar `load_todos()`               | Leer 3 columnas, migrar formato antiguo (1 columna) al nuevo automáticamente | Tarea 3    |
| 8  | Resolver ruta del archivo con `pathlib` | Asegurar que `todos.csv` se resuelva siempre en el directorio raíz         | Tarea 6 y 7 |

## Fase 3: Nuevas funcionalidades (estados y filtros)

| #  | Tarea                                   | Descripción                                                                | Depende de |
|----|-----------------------------------------|----------------------------------------------------------------------------|------------|
| 9  | Implementar `change_status(number, new_status)` | Cambiar el estado de una tarea, validando que el estado sea uno de los 3 válidos | Tarea 5    |
| 10 | Implementar `filter_by_status(status)`  | Mostrar solo tareas que coinciden con el estado indicado                   | Tarea 4    |

## Fase 4: Menú actualizado y ensamblado final

| #  | Tarea                                        | Descripción                                                         | Depende de |
|----|----------------------------------------------|---------------------------------------------------------------------|------------|
| 11 | Carga automática al inicio                   | Llamar a `load_todos()` al arrancar `main()`, con mensaje informativo | Tarea 7    |
| 12 | Actualizar el menú a 8 opciones              | Agregar opciones "Cambiar estado" y "Filtrar por estado", cargar ejemplos en la opción 5 y pedir confirmación al salir con cambios pendientes | Tarea 11   |
| 13 | Prueba funcional completa                    | Ejecutar la aplicación y verificar las rutas, incluido el bloqueo de eliminación, la carga de ejemplos y la confirmación al salir | Tarea 12   |

---

## Diagrama de dependencias

```
Tarea 1   (main.py esqueleto)
   └── Tarea 2   (lista de diccionarios)
         └── Tarea 3   (add_one_task con status y fecha)
               └── Tarea 4   (print_list actualizado)
                     └── Tarea 5   (delete_task con bloqueo)
                     └── Tarea 6   (save_todos 3 columnas)
                     └── Tarea 7   (load_todos con migración)
                           └── Tarea 8   (ruta pathlib)
                           └── Tarea 9   (change_status)
                               └── Tarea 10  (filter_by_status)
                               └── Tarea 11  (carga automática)
                                     └── Tarea 12  (menú 8 opciones)
                                           └── Tarea 13  (prueba final)
```

---

## Orden de ejecución recomendado

1. T-01 → T-02 → T-03 → T-04 → T-05 (Fase 1)
2. T-06 → T-07 → T-08 (Fase 2)
3. T-09 → T-10 (Fase 3)
4. T-11 → T-12 → T-13 (Fase 4)

Cada tarea debe completarse y verificarse antes de pasar a la siguiente.
