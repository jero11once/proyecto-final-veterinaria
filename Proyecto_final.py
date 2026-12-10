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

def buscar_cita_por_mascota(citas, nombre_mascota):
    i = 0
    while i < len(citas):
        if citas[i]["mascota"].lower() == nombre_mascota.strip().lower():
            return citas[i]
        i += 1
    return None

def buscar_cita_por_horario(citas, horario):
    i = 0
    while i < len(citas):
        if citas[i]["horario"] == horario:
            return citas[i]
        i += 1
    return None

def obtener_horarios_libres(citas):
    libres = []
    for h in HORARIOS:
        if buscar_cita_por_horario(citas, h) is None:
            libres.append(h)
    return libres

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

def agendar_cita(mascotas, citas):
    print("\n--- AGENDAR CITA ---")
    if len(mascotas) == 0:
        print("Error: No hay mascotas registradas en el sistema.")
        return
    libres = obtener_horarios_libres(citas)
    if len(libres) == 0:
        print("No hay horarios disponibles para agendar citas.")
        return
    nombre = input("Nombre de la mascota registrada: ").strip()
    mascota = buscar_mascota(mascotas, nombre)
    if mascota is None:
        print("Error: La mascota no esta registrada.")
        return
    if buscar_cita_por_mascota(citas, mascota["nombre"]) is not None:
        print("Error: Esta mascota ya tiene una cita activa.")
        return
    print("Horarios disponibles:")
    for h in libres:
        print("-", h)
    horario = input("Seleccione el horario (ej. 8:00): ").strip()
    if horario not in HORARIOS:
        print("Error: Horario invalido.")
        return
    if buscar_cita_por_horario(citas, horario) is not None:
        print("Error: Ese horario ya se encuentra ocupado.")
        return
    print("Servicios disponibles:")
    print("1. Consulta ($45000)")
    print("2. Vacunacion ($60000)")
    print("3. Bano ($35000)")
    op_serv = input("Seleccione el servicio (1-3): ").strip()
    if op_serv == "1":
        servicio = "consulta"
    elif op_serv == "2":
        servicio = "vacunacion"
    elif op_serv == "3":
        servicio = "bano"
    else:
        print("Error: Servicio no valido.")
        return
    adicional_txt = input("Costo adicional (decimal >= 0, puede ser 0): ").strip()
    valido = True
    puntos = 0
    if adicional_txt == "":
        valido = False
    for c in adicional_txt:
        if c == ".":
            puntos += 1
            if puntos > 1:
                valido = False
        elif c < "0" or c > "9":
            valido = False
    if not valido or adicional_txt == ".":
        print("Error: El costo adicional debe ser un numero decimal mayor o igual a 0.")
        return
    costo_adicional = float(adicional_txt)
    costo_total = SERVICIOS[servicio] + costo_adicional
    cita = {
        "horario": horario,
        "mascota": mascota["nombre"],
        "servicio": servicio,
        "responsable": mascota["responsable"],
        "costo_base": SERVICIOS[servicio],
        "costo_adicional": costo_adicional,
        "costo_total": costo_total
    }
    citas.append(cita)
    print("Cita agendada exitosamente. Costo total: $", costo_total)

def mostrar_agenda(citas):
    print("\n--- AGENDA DEL DIA ---")
    if len(citas) == 0:
        print("No hay citas agendadas.")
        return
    for h in HORARIOS:
        cita = buscar_cita_por_horario(citas, h)
        if cita is not None:
            print("Horario:", cita["horario"], "| Mascota:", cita["mascota"], "| Servicio:", cita["servicio"], "| Responsable:", cita["responsable"], "| Costo total: $", cita["costo_total"])

def modificar_responsable(mascotas, citas):
    print("\n--- MODIFICAR RESPONSABLE ---")
    if len(mascotas) == 0:
        print("No hay mascotas registradas.")
        return
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    mascota = buscar_mascota(mascotas, nombre)
    if mascota is None:
        print("No se encontro ninguna mascota con ese nombre.")
        return
    cita = buscar_cita_por_mascota(citas, mascota["nombre"])
    print("\nESTADO ANTES DEL CAMBIO:")
    print("Mascota:", mascota["nombre"], "| Especie:", mascota["especie"], "| Responsable:", mascota["responsable"])
    if cita is not None:
        print("Cita activa -> Horario:", cita["horario"], "| Servicio:", cita["servicio"], "| Responsable en cita:", cita["responsable"])
    nuevo_responsable = input("\nIngrese el nuevo responsable: ").strip()
    if nuevo_responsable == "":
        print("Error: El nuevo responsable no puede estar vacio.")
        return
    mascota["responsable"] = nuevo_responsable
    if cita is not None:
        cita["responsable"] = nuevo_responsable
    print("\nESTADO DESPUES DEL CAMBIO:")
    print("Mascota:", mascota["nombre"], "| Especie:", mascota["especie"], "| Responsable:", mascota["responsable"])
    if cita is not None:
        print("Cita activa -> Horario:", cita["horario"], "| Servicio:", cita["servicio"], "| Responsable en cita:", cita["responsable"])

def cancelar_cita(citas):
    print("\n--- CANCELAR CITA ---")
    if len(citas) == 0:
        print("No hay citas activas para cancelar.")
        return
    print("1. Buscar cita por nombre de mascota")
    print("2. Buscar cita por horario")
    opcion = input("Seleccione una opcion: ").strip()
    cita_encontrada = None
    if opcion == "1":
        nombre = input("Ingrese el nombre de la mascota: ").strip()
        cita_encontrada = buscar_cita_por_mascota(citas, nombre)
    elif opcion == "2":
        horario = input("Ingrese el horario (ej. 8:00): ").strip()
        cita_encontrada = buscar_cita_por_horario(citas, horario)
    else:
        print("Opcion no valida.")
        return
    if cita_encontrada is None:
        print("No se encontro una cita activa con esos datos.")
        return
    print("\nESTADO ANTES DE CANCELAR:")
    print("Cita a cancelar -> Horario:", cita_encontrada["horario"], "| Mascota:", cita_encontrada["mascota"], "| Servicio:", cita_encontrada["servicio"], "| Costo total: $", cita_encontrada["costo_total"])
    print("Horarios libres antes:", obtener_horarios_libres(citas))
    citas.remove(cita_encontrada)
    print("\nESTADO DESPUES DE CANCELAR:")
    print("La cita de", cita_encontrada["mascota"], "fue cancelada y el horario", cita_encontrada["horario"], "quedo libre.")
    print("Horarios libres ahora:", obtener_horarios_libres(citas))

def mostrar_resumen(citas):
    print("\n--- RESUMEN DEL DIA ---")
    libres = obtener_horarios_libres(citas)
    total_recaudado = 0.0
    cant_consulta = 0
    cant_vacunacion = 0
    cant_bano = 0
    for c in citas:
        total_recaudado += c["costo_total"]
        if c["servicio"] == "consulta":
            cant_consulta += 1
        elif c["servicio"] == "vacunacion":
            cant_vacunacion += 1
        elif c["servicio"] == "bano":
            cant_bano += 1
    print("Citas activas:", len(citas))
    print("Horarios libres:", libres)
    print("Total estimado recaudado: $", total_recaudado)
    print("Cantidad por servicio:")
    print("- Consulta:", cant_consulta)
    print("- Vacunacion:", cant_vacunacion)
    print("- Bano:", cant_bano)

def main():
    mascotas = []
    citas = []
    while True:
        print("\n==============================================")
        print("PROYECTO FINAL 3 - CITAS VETERINARIAS")
        print("Estudiante: Jeronimo Giraldo | Codigo: 81012")
        print("==============================================")
        print("1. Registrar mascota")
        print("2. Consultar mascotas y buscar por nombre")
        print("3. Agendar cita")
        print("4. Mostrar agenda")
        print("5. Modificar responsable de una mascota")
        print("6. Cancelar una cita")
        print("7. Resumen")
        print("8. Salir")
        opcion = input("Seleccione una opcion: ").strip()
        if opcion == "1":
            registrar_mascota(mascotas)
        elif opcion == "2":
            consultar_mascotas(mascotas)
        elif opcion == "3":
            agendar_cita(mascotas, citas)
        elif opcion == "4":
            mostrar_agenda(citas)
        elif opcion == "5":
            modificar_responsable(mascotas, citas)
        elif opcion == "6":
            cancelar_cita(citas)
        elif opcion == "7":
            mostrar_resumen(citas)
        elif opcion == "8":
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion invalida. Intente nuevamente.")

main()
