usuarios = []

def mostrar_menu():
    print("\nMENÚ DE USUARIO")
    print("1. Agregar usuario")
    print("2. Mostrar todos los usuarios")
    print("3. Buscar un usuario")
    print("4. Eliminar un usuario")
    print("5. Salir")

def agregar_usuario(lista):
    nombre = input("Ingrese el nombre del usuario: ")
    edad = input("Ingrese la edad del usuario: ")
    correo = input("Ingrese el correo del usuario: ")
    usuario = {"nombre": nombre, "edad": edad, "correo": correo}
    lista.append(usuario)
    print("Usuario agregado correctamente.")

def mostrar_usuarios(lista):
    if not lista:
        print("No hay usuarios registrados.")
        return
    print("\nLista de usuarios:")
    for idx, usuario in enumerate(lista, start=1):
        print(f"{idx}. Nombre: {usuario['nombre']}, Edad: {usuario['edad']}, Correo: {usuario['correo']}")

def buscar_usuario(lista):
    nombre = input("Ingrese el nombre del usuario a buscar: ")
    for usuario in lista:
        if usuario["nombre"].lower() == nombre.lower():
            print(f"Usuario encontrado: Nombre: {usuario['nombre']}, Edad: {usuario['edad']}, Correo: {usuario['correo']}")
            return
    print("Usuario no encontrado.")

def eliminar_usuario(lista):
    nombre = input("Ingrese el nombre del usuario a eliminar: ")
    for usuario in lista:
        if usuario["nombre"].lower() == nombre.lower():
            lista.remove(usuario)
            print("Usuario eliminado correctamente.")
            return
    print("Usuario no encontrado.")

def menu_principal():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ")

        if opcion == "1":
            agregar_usuario(usuarios)
        elif opcion == "2":
            mostrar_usuarios(usuarios)
        elif opcion == "3":
            buscar_usuario(usuarios)
        elif opcion == "4":
            eliminar_usuario(usuarios)
        elif opcion == "5":
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida.")

menu_principal()