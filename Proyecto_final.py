HORARIOS = ["8:00", "9:00", "10:00", "11:00"]
SERVICIOS = {
    "consulta": 45000.0,
    "vacunacion": 60000.0,
    "bano": 35000.0
}

def buscar_mascota(mascotas, nombre):
    i = 0
    while i < len(mascotas):
        if mascotas[i]["nombre"].lower() == nombre.strip().lower():
            return mascotas[i]
        i += 1
    return None

def registrar_mascota(mascotas):
    print("\n--- REGISTRAR MASCOTA ---")
    nombre = input("Nombre de la mascota: ").strip()
    if nombre == "":
        print("Error: El nombre de la mascota no puede estar vacio.")
        return
    if buscar_mascota(mascotas, nombre) is not None:
        print("Error: Ya existe una mascota registrada con ese nombre.")
        return
    especie = input("Especie: ").strip()
    if especie == "":
        print("Error: La especie no puede estar vacia.")
        return
    responsable = input("Nombre del responsable: ").strip()
    if responsable == "":
        print("Error: El nombre del responsable no puede estar vacio.")
        return
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "responsable": responsable
    }
    mascotas.append(mascota)
    print("Mascota registrada correctamente.")

def consultar_mascotas(mascotas):
    print("\n--- CONSULTAR MASCOTAS ---")
    if len(mascotas) == 0:
        print("No hay mascotas registradas.")
        return
    print("1. Ver todas las mascotas")
    print("2. Buscar mascota por nombre")
    opcion = input("Seleccione una opcion: ").strip()
    if opcion == "1":
        print("\nLista de mascotas registradas:")
        for m in mascotas:
            print("Nombre:", m["nombre"], "| Especie:", m["especie"], "| Responsable:", m["responsable"])
    elif opcion == "2":
        nombre = input("Ingrese el nombre de la mascota a buscar: ").strip()
        m = buscar_mascota(mascotas, nombre)
        if m is None:
            print("No se encontro ninguna mascota con ese nombre.")
        else:
            print("Nombre:", m["nombre"], "| Especie:", m["especie"], "| Responsable:", m["responsable"])
    else:
        print("Opcion no valida.")

def main():
    mascotas = []
    while True:
        print("\n==============================================")
        print("PROYECTO FINAL 3 - CITAS VETERINARIAS")
        print("Estudiante: Jeronimo Giraldo | Codigo: 81012")
        print("==============================================")
        print("1. Registrar mascota")
        print("2. Consultar mascotas y buscar por nombre")
        print("8. Salir")
        opcion = input("Seleccione una opcion: ").strip()
        if opcion == "1":
            registrar_mascota(mascotas)
        elif opcion == "2":
            consultar_mascotas(mascotas)
        elif opcion == "8":
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion invalida. Intente nuevamente.")

main()
