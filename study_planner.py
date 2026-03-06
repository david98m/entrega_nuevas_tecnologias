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

# prueba de commit