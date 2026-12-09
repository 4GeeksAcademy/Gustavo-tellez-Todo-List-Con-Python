# CONTEXTO INICIAL DEL PROYECTO
## Lista de tareas CLI en Python

### 1. Descripción general

El proyecto consiste en desarrollar una aplicación de gestión de tareas desde la línea de comandos (CLI), utilizando Python.

La aplicación está pensada para un equipo de operaciones de una pequeña empresa de logística. Actualmente, los coordinadores registran sus tareas pendientes en diferentes lugares, como mensajes de chat y notas sueltas. Esta forma de trabajar dificulta el seguimiento de las tareas y provoca que algunas gestiones importantes se pierdan cuando cambia el turno de trabajo.

Para solucionar este problema, el product manager ha solicitado desarrollar una herramienta ligera, sencilla y funcional que permita centralizar la gestión de tareas desde una terminal.

La aplicación debe permitir registrar nuevas tareas, consultar las tareas pendientes, eliminar las tareas completadas y conservar la información entre distintas sesiones mediante un archivo local.

El objetivo es construir una primera versión funcional que el equipo de operaciones pueda probar.

---

### 2. Objetivo principal

Desarrollar una aplicación CLI en Python que permita gestionar una lista de tareas pendientes y mantener su información guardada en un archivo CSV.

El usuario debe poder interactuar con la aplicación desde la terminal, sin necesidad de utilizar una interfaz gráfica.

La aplicación debe permitir realizar las operaciones principales de gestión de tareas:

- Crear nuevas tareas.
- Consultar las tareas registradas.
- Eliminar tareas mediante su posición numérica.
- Guardar las tareas en un archivo local.
- Recuperar las tareas guardadas anteriormente.

La aplicación debe funcionar durante una misma ejecución, permitiendo agregar tantas tareas como sea necesario.

---

### 3. Contexto de uso

La herramienta está destinada a coordinadores operativos que necesitan gestionar tareas pendientes durante su jornada laboral.

El funcionamiento esperado es el siguiente:

1. Un coordinador recibe una nueva tarea y la registra en la aplicación.
2. Puede consultar la lista completa de tareas pendientes.
3. Cada tarea aparece identificada mediante una posición numérica.
4. Cuando una tarea se completa, el coordinador puede eliminarla indicando su número.
5. Los cambios pueden guardarse en un archivo CSV.
6. Cuando se vuelve a iniciar la aplicación, las tareas guardadas pueden recuperarse para continuar trabajando.

La persistencia es especialmente importante porque los coordinadores pueden cerrar y volver a abrir sus terminales durante el día.

---

### 4. Funcionalidades obligatorias

El proyecto debe implementar las siguientes funciones:

#### 4.1. `add_one_task(title)`

Permite agregar una nueva tarea a la lista de tareas en memoria.

- Recibe el título de la tarea como argumento.
- Incorpora la nueva tarea a la lista activa.
- Debe permitir agregar tantas tareas como necesite el usuario.

#### 4.2. `print_list()`

Permite mostrar todas las tareas pendientes.

- Muestra las tareas registradas.
- Presenta cada tarea con una posición numérica clara.
- Mantiene el orden de las tareas en la lista.
- Las posiciones deben permitir que el usuario identifique qué tarea desea eliminar.

#### 4.3. `delete_task(number_to_delete)`

Permite eliminar una tarea utilizando su posición numérica.

- Recibe como argumento el número de la tarea que se desea eliminar.
- Elimina la tarea correspondiente de la lista.
- Actualiza la lista después de la eliminación.
- Las posiciones deben reflejar correctamente el nuevo orden de las tareas.

#### 4.4. `save_todos()`

Permite guardar las tareas actuales en un archivo llamado `todos.csv`.

- Persiste la información de la lista actual.
- Utiliza el archivo `todos.csv`.
- El formato guardado debe permitir recuperar posteriormente las tareas.

#### 4.5. `load_todos()`

Permite recuperar las tareas almacenadas en `todos.csv`.

- Lee el contenido del archivo.
- Reconstruye la lista de tareas en memoria.
- Permite continuar trabajando con las tareas guardadas anteriormente.

---

### 5. Persistencia de datos

La aplicación debe utilizar un archivo local llamado:

`todos.csv`

Este archivo será el mecanismo de almacenamiento de las tareas.

Su finalidad es evitar que la información se pierda cuando se cierre la terminal o finalice la ejecución del programa.

El sistema debe permitir:

- Guardar las tareas actuales.
- Recuperar las tareas guardadas.
- Continuar gestionando la lista después de cargar los datos.

El enunciado no especifica todavía la estructura exacta de las columnas del CSV. Esta decisión deberá analizarse durante la definición técnica del proyecto.

---

### 6. Interacción desde la línea de comandos

Toda la experiencia debe funcionar desde la terminal.

El usuario debe disponer de un flujo que permita realizar las operaciones de gestión de tareas sin necesidad de modificar directamente el código.

La aplicación debe ofrecer una experiencia consistente para:

- Introducir nuevas tareas.
- Consultar la lista.
- Seleccionar una tarea para eliminarla.
- Guardar los cambios.
- Recuperar las tareas existentes.

El diseño concreto del menú o mecanismo de interacción deberá definirse durante la planificación técnica, respetando la referencia visual proporcionada por el ejercicio.

---

### 7. Restricciones técnicas

El proyecto debe desarrollarse utilizando Python y exclusivamente herramientas de la librería estándar para la entrada y salida de archivos y el manejo de la línea de comandos.

No deben incorporarse dependencias externas para resolver las funcionalidades del ejercicio.

La implementación debe respetar las siguientes condiciones:

- Utilizar Python.
- Trabajar desde la línea de comandos.
- Utilizar el archivo `todos.csv` para persistencia.
- Implementar las cinco funciones solicitadas.
- Permitir múltiples operaciones durante una misma ejecución.
- Mantener la solución sencilla y coherente con el alcance del ejercicio.

---

### 8. Funcionalidades fuera del alcance

La edición o actualización de una tarea existente no forma parte de esta versión.

El flujo previsto para modificar una tarea consiste en eliminarla y crearla nuevamente con el título actualizado.

No se deben incorporar funcionalidades adicionales que compliquen innecesariamente el proyecto o se alejen de los requisitos originales.

---

### 9. Criterios de evaluación

El proyecto será evaluado según los siguientes aspectos:

**Gestión de tareas**
- `add_one_task(title)` agrega correctamente nuevas tareas.
- `print_list()` muestra las tareas en orden y con posiciones numéricas.
- `delete_task(number_to_delete)` elimina la tarea correcta y actualiza la lista.

**Persistencia**
- `save_todos()` guarda correctamente las tareas en `todos.csv`.
- `load_todos()` recupera correctamente las tareas desde el archivo.

**Funcionamiento general**
- La aplicación permite crear, listar, eliminar, guardar y cargar tareas.
- El flujo de interacción desde la CLI es consistente.
- El usuario puede agregar tantas tareas como necesite durante una misma ejecución.

---

### 10. Alcance de esta primera versión

El resultado esperado es una aplicación CLI funcional, ligera y fácil de utilizar.

La prioridad es cumplir todos los requisitos del ejercicio y garantizar que las operaciones de gestión y persistencia funcionen correctamente.

No se busca desarrollar una aplicación empresarial compleja, sino una primera versión que permita al equipo de operaciones probar el flujo de trabajo propuesto.

---

### 11. Instrucciones para el agente

Utiliza este documento como contexto inicial para comprender el proyecto.

En esta etapa:

- Lee y analiza el contexto completo.
- Identifica los requisitos funcionales y técnicos.
- Revisa la estructura actual del repositorio.
- Identifica los archivos y recursos existentes.
- Detecta las decisiones técnicas que todavía están pendientes.
- Señala cualquier información que necesites aclarar.

**No comiences a programar ni modifiques archivos todavía.**

Tampoco tomes decisiones de arquitectura definitivas sin presentarlas previamente.

El siguiente paso será elaborar la propuesta de especificaciones (`spec.md`), que revisaremos y aprobaremos antes de continuar con el plan de implementación (`plan.md`) y el desglose de tareas (`tasks.md`).