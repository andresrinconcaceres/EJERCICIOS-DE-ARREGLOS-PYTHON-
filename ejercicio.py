usuarios = []


def agregar_usuario():
    nombre = input("Ingrese el nombre del usuario: ")
    edad = int(input("Ingrese la edad del usuario: "))
    usuario = {"nombre": nombre, "edad": edad}
    usuarios.append(usuario)
    print(f"✅ Usuario {nombre} agregado correctamente.\n")


def mostrar_usuarios():
    if len(usuarios) == 0:
        print("⚠️ No hay usuarios registrados.\n")
    else:
        print("\n--- Lista de Usuarios ---")
        for i, usuario in enumerate(usuarios, 1):
            print(f"{i}. Nombre: {usuario['nombre']}, Edad: {usuario['edad']}")
        print()


def buscar_usuario():
    nombre = input("Ingrese el nombre a buscar: ")
    for usuario in usuarios:
        if usuario["nombre"].lower() == nombre.lower():
            print(f"✅ Usuario encontrado -> Nombre: {usuario['nombre']}, Edad: {usuario['edad']}\n")
            return
    print("⚠️ Usuario no encontrado.\n")


def eliminar_usuario():
    nombre = input("Ingrese el nombre del usuario a eliminar: ")
    for usuario in usuarios:
        if usuario["nombre"].lower() == nombre.lower():
            usuarios.remove(usuario)
            print(f"🗑️ Usuario {nombre} eliminado correctamente.\n")
            return
    print("⚠️ Usuario no encontrado.\n")


def menu():
    while True:
        print("===== MENÚ DE USUARIOS =====")
        print("1. Agregar usuario")
        print("2. Mostrar usuarios")
        print("3. Buscar usuario")
        print("4. Eliminar usuario")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_usuario()
        elif opcion == "2":
            mostrar_usuarios()
        elif opcion == "3":
            buscar_usuario()
        elif opcion == "4":
            eliminar_usuario()
        elif opcion == "5":
            print("👋 Programa finalizado. ¡Hasta luego!")
            break
        else:
            print("⚠️ Opción no válida, intente de nuevo.\n")

if __name__ == "__main__":
    menu()
