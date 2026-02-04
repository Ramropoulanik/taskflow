# TaskFlow 🌊✅

TaskFlow es un gestor de tareas de línea de comandos (CLI) minimalista y potente. Permite crear, listar, completar y eliminar tareas, guardando todo automáticamente en un archivo local (JSON) para que nunca pierdas tu progreso.

## 🚀 Características

-   **Persistencia de Datos:** Las tareas se guardan en `taskflow.json`.
-   **CRUD Completo:** Create (Añadir), Read (Listar), Update (Completar), Delete (Borrar).
-   **Interfaz Visual:** Indicadores visuales de estado (✅ / ❌).
-   **Feedback Inmediato:** Confirmaciones claras para cada acción.

## 🛠️ Tecnologías

-   Python 3.x
-   Módulo `json` nativo
-   Módulo `sys` para argumentos de consola

## 💻 Guía de Uso

1. **Añadir una tarea nueva:**
   ```bash
   python3 taskflow.py add "Estudiar Python"
   ```

2. Ver todas las tareas (con sus IDs):
    ```bash
    python3 taskflow.py list
    ```
    Salida de ejemplo:

    0. [❌] Estudiar Python
    1. [✅] Comprar café

3. Marcar una tarea como completada: Usa el ID numérico que aparece en la lista:

    ```bash
    python3 taskflow.py complete 0
    ```

4. Eliminar una tarea:

    ```bash
    python3 taskflow.py delete 1
    ```

## 📄 Instalación

1. Clona este repositorio.
2. Asegúrate de tener Python 3 instalado.
3. ¡Listo! No requiere librerías externas.

