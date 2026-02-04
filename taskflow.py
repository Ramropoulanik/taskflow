import sys
import json
import os

FILE_NAME = "taskflow.json"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(title):
    tasks = load_tasks()
    new_task = {"title": title, "completed": False}
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"✅ Tarea añadida: '{title}'")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("📭 No hay tareas pendientes.")
        return

    print("\n📝 Tu lista de tareas:")
    print("---------------------")
    for i, task in enumerate(tasks):
        status = "✅" if task["completed"] else "❌"
        print(f"{i}. [{status}] {task['title']}")
    print("---------------------\n")

def complete_task(index):
    tasks = load_tasks()
    if index < 0 or index >= len(tasks):
        print("🚫 Error: Ese número de tarea no existe.")
        return

    tasks[index]["completed"] = True
    save_tasks(tasks)
    print(f"🎉 Tarea '{tasks[index]['title']}' completada!")

def delete_task(index):
    tasks = load_tasks()
    if index < 0 or index >= len(tasks):
        print("🚫 Error: Ese número de tarea no existe.")
        return
    
    # .pop(index) elimina el elemento en esa posición y lo devuelve
    removed_task = tasks.pop(index)
    save_tasks(tasks)
    print(f"🗑️ Tarea eliminada: '{removed_task['title']}'")

def main():
    if len(sys.argv) < 2:
        print("\n🚀 Uso de TaskFlow:")
        print("  python3 taskflow.py add 'Titulo'   -> Añadir tarea")
        print("  python3 taskflow.py list           -> Ver tareas")
        print("  python3 taskflow.py complete [ID]  -> Completar tarea")
        print("  python3 taskflow.py delete [ID]    -> Borrar tarea\n")
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("⚠️ Error: Falta el título.")
            return
        title = sys.argv[2]
        add_task(title)
    
    elif command == "list":
        list_tasks()

    elif command == "complete":
        if len(sys.argv) < 3:
            print("⚠️ Error: Falta el ID.")
            return
        try:
            index = int(sys.argv[2])
            complete_task(index)
        except ValueError:
            print("🚫 Error: El ID debe ser un número.")

    elif command == "delete":
        if len(sys.argv) < 3:
            print("⚠️ Error: Falta el ID para borrar.")
            return
        try:
            index = int(sys.argv[2])
            delete_task(index)
        except ValueError:
            print("🚫 Error: El ID debe ser un número.")
        
    else:
        print("🚫 Comando no reconocido.")

if __name__ == "__main__":
    main()