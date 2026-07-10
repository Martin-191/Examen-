planes = {
'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}
inscripciones = {
'F001': [14990, 30],
'F002': [22990, 10],
'F003': [39990, 0],
'F004': [35990, 6],
'F005': [159990, 2],
'F006': [18990, 15],
}

def leer_opcion():
    print("""========== MENÚ PRINCIPAL ==========
1. Cupos por tipo de plan
2. Búsqueda de planes por rango de precio
3. Actualizar precio de plan
4. Agregar plan
5. Eliminar plan
6. Salir
=====================================
""")
    while True:
        try:
            opcion = int(input("Ingrese una opcion: "))
        except ValueError:
            print("Error, debe ingrese solo numeros")
        else:
            if not 1 <= opcion <= 6:
                print("Error, debe ingresar una opcion valida (1-6)")
            else:
                return opcion
            
def cupos_tipo(tipo,planes,isnscripcion):
    total = 0
    for plan in planes:
        if tipo == planes[plan][1]:
            total += isnscripcion[plan][1]
    print(total)

def busqueda_precio(p_min, p_max, inscripcion, planes,):
    plan = []
    validacion = False
    if not(p_min >= 0) or not(p_max >= 0):
        print("error, los valores no pueden ser mnores a 0")
        return
    elif p_min > p_max:
        print("error, el valor minimo no puede ser mayor al maximo")
        return
    else:
        for valor in inscripcion:
            if (p_min <= inscripcion[valor][0] <= p_max) and (inscripcion[valor][1] != 0):
                plan.append(f"{planes[valor][0]} --- {valor}")
                validacion = True
        if validacion:
            print(plan)
        else:
            print("No hay planes en ese rango de precios.")
        

def buscar_codigo(codigo, plan):
    for valor in plan:
        if valor == codigo:
            return True
    else:
        return False
    
def actualizar_precio(codigo, nuevo_precio, inscripcion):
    if buscar_codigo(codigo):
        inscripcion[codigo][0] = nuevo_precio
        return True
    else:
        return False
    
def vali_cod(codigo):
    if "" in codigo:
        print("error no puede tener espacios")
        return False
    elif " " in codigo:
        print("error no puede estar vacio")
        return False
    else:
        True
def vali_nombre(nomb):
    if "" in nomb:
        print("error no puede tener espacios") 
        return False
    else:
        return True
def vali_tipo(tipo):
    if (tipo in "mensual") or (tipo in"trimestral") or (tipo in "anual"):
        return True
    else:
        print("error debe una opcion valida (mensual, trimestral, anual)")
        False
def vali_duracion(duracion):
    if duracion > 0:
        return True
    else:
        print("error debe ser un numero mayor a 0")
        return False
def vali_piscina(acceso):
    if acceso in "n" or acceso in "s":
        return True
    else:
        print("error, debe ser una opcion valida (s/n)")
        return False
def vali_clases(acceso):
    if acceso in "n" or acceso in "s":
        return True
    else:
        print("error, debe ser una opcion valida (s/n)")
        return False
def vali_horario(horario):
    if "" in horario: 
        print("error no debe estar vacio")
        return False
    elif " " in horario:
        print("error no debe contener espacios")
        return False
    else:
        return True
def vali_precio(precio):
    if precio > 0:
        return True
    else:
        print("error debe ser un numero mayor a 0")
        return False
def vali_cupos(cupos):
    if cupos >= 0:
        return True
    else:
        print("error debe ser un numero mayor o igual a 0")
        return False
def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, plan, inscripcion):
    if buscar_codigo(codigo):
        return False
    else:
        datos = [nombre, tipo, duracion, acceso_piscina, incluye_clases, horario]
        plan[codigo] = datos
        datos_2 = [precio, cupos]
        inscripcion[codigo] = datos_2
        return True
def eliminar_plan(codigo, plan, inscripcion):
    if buscar_codigo(codigo):
        del plan[codigo]
        del inscripcion[codigo]
        return True
    else:
        return False


while True:
    opcion = leer_opcion()
    match opcion:

        case 1:
            tipo_plan = input("ingrese el tipo de plan: ").strip().lower()
            cupos_tipo(tipo_plan,planes,inscripciones)

        case 2:
            while True:
                try:
                    precio_min = int(input("Ingrese un valor minimo: "))
                    precio_maximo = int(input("ingrese un valor maximo: "))
                except ValueError:
                    print("Debe ingresar valores enteros")
                else:
                    busqueda_precio(precio_min, precio_maximo,inscripciones,planes,)
                    continue     

        case 3:
            while True:
                plan = input("ingrese el plan que desea acualizar: ").strip().lower()
                try:
                    precio = int(input("ingrese nuevo valor: "))
                except ValueError:
                    print("error debe ingresar un numero entero")
                    continue
                else:
                    if buscar_codigo(plan,planes):
                        if actualizar_precio(plan, precio, inscripciones):
                            print("Precio actuaizado")
                        else:
                            print("El codigo no existe")
                    repetir = input("¿Desea actualizar otro precio (s/n)").strip().lower()
                    if repetir == "s" or repetir == "n":
                        break

        case 4:
            codigo = input("Ingrese el codigo: ").strip()
            if not vali_cod(codigo):
                continue
            nombre = input("ingrese el nombre: ").strip()
            if not vali_nombre(nombre):
                continue
            tipo = input("ingrese (menusal, trimestral, anual): ").strip().lower()
            if not vali_tipo(tipo):
                continue
            try:
                duracion  = int(input("duracion : "))
            except ValueError:
                print("error debe ingresar un numero entero")
                continue
            else:
                if not vali_duracion(duracion):
                    continue
            acceso_piscina = input("acceso a la pscina (s/n): ").strip().lower()
            if not vali_piscina(acceso_piscina):
                continue
            incluye_clases = input("Incluye clases (s/n): ").strip().lower()
            if not vali_clases(incluye_clases):
                continue
            horario = input("Ingrese hrario ").strip().lower()
            if not vali_horario(horario):
                continue
            try:
                precio = int(input("ingrese un valor: "))
            except ValueError:
                print("error debe ingresar un numero entero")
                continue
            else:
                if not vali_precio(precio):
                    continue
            try:
                cupos = int(input("Ingese cupos disponibles: "))
            except ValueError:
                print("error debe ser un numero entero")
                continue
            else:
                if not vali_cupos(cupos):
                    continue
            if agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, planes, inscripciones):
                print("Plan agregado")
            else:
                print("Plan no agregado")

        case 5:
            codigo = input("ingrese el codigo que desea eliminar: ").lower().strip()
            if eliminar_plan(codigo,planes, inscripciones):
                print("Plan eliminado")
            else:
                print("El codigo no existe")

        case 6:
            print("programa finalizado")
            break