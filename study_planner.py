# --- DICCIONARIOS ---
usuarios_registrados = [] 
pendientes = []      

def registrar_usuario():
    print("\n--- Registro de Usuario Nuevo ---")
    usuario = input("Ingrese su nombre de usuario: ")
    password = input("Cree su contraseña: ")
    
    # Guardamos en el diccionario de usuarios registrados
    nuevo_user = {"user": usuario, "pass": password}
    usuarios_registrados.append(nuevo_user)
    print(f"Usuario '{usuario}' registrado con éxito.")

def iniciar_sesion():
    print("\n--- Ingreso a StudyPlanner ---")
    usuario = input("Usuario: ")
    password = input("Contraseña: ")
    
    for u in usuarios_registrados:
        if u["user"] == usuario and u["pass"] == password:
            print(f"¡Bienvenido de nuevo, {usuario}!")
            return True
    
    print(" Usuario o contraseña incorrectos. intetelo de nuevo.")
    return False

def login():
    while True:
        print("\n=== BIENVENIDO A STUDYPLANNER ===")
        print("1. Iniciar Sesión")
        print("2. Registrarse")
        print("3. Salir")
        
        opcion = input("Elija una opción: ")
        
        if opcion == "1":
            if iniciar_sesion():
                menu_estudio() 
        elif opcion == "2":
            registrar_usuario()
        elif opcion == "3":
            print("Gracias por usar StudyPlanner. ¡Hasta luego!")
            break

def registrar_tarea():
    print("\n--- Registro de Nueva Tarea ---")
    materia = input("Materia: ")
    tarea = input("Descripción de la tarea: ")
    fecha = input("Fecha de entrega: ")
    pendientes.append({"materia": materia, "tarea": tarea, "fecha": fecha, "entregado": False})
    print(f"Tarea guardada.")

def mostrar_tareas():
    if not pendientes:
        print("\n No tienes tareas pendientes.")
        return
    print("\n--- LISTA DE TRABAJOS ---")
    for i, item in enumerate(pendientes):
        estado = "ENTREGADO" if item["entregado"] else "PENDIENTE"
        print(f"{i + 1}. [{item['materia']}] {item['tarea']} - {estado}")

def marcar_entregado():
    mostrar_tareas()
    if not pendientes: return
    try:
        indice = int(input("\nNúmero de tarea completada: ")) - 1
        if 0 <= indice < len(pendientes):
            pendientes[indice]["entregado"] = True
            print("¡Completada!")
    except ValueError: print("Dato inválido.")

def menu_estudio():
    while True:
        print("\n--- MENU STUDYPLANNER ---")
        print("1. Registrar Trabajo")
        print("2. Ver Tareas")
        print("3. Marcar Entregada")
        print("4. Cerrar Sesión")
        op = input("Seleccione: ")
        if op == "1": registrar_tarea()
        elif op == "2": mostrar_tareas()
        elif op == "3": marcar_entregado()
        elif op == "4": break

if __name__ == "__main__":    login()        