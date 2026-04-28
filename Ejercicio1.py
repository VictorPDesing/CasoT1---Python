class PuestoTrabajo:
    def __init__(self, cod, desc, area, plazas, sueldo):
        self.codigo = cod
        self.descripcion = desc
        self.areaSolicitante = area
        self.plazasRequeridas = plazas
        self.sueldo = sueldo

    def __str__(self):
        return f"Cod: {self.codigo} | {self.descripcion} | {self.areaSolicitante} | Plazas: {self.plazasRequeridas} | Sueldo: {self.sueldo}"

lista_puestos = []


def BusqBinRecursiva(lista, bajo, alto, valor):
    if alto >= bajo:
        medio = (bajo + alto) // 2
        if lista[medio].sueldo == valor:
            return medio

        elif lista[medio].sueldo < valor: 
            return BusqBinRecursiva(lista, bajo, medio - 1, valor)
        else:
            return BusqBinRecursiva(lista, medio + 1, alto, valor)
    return -1

def ord_burbuja(): 
    n = len(lista_puestos)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista_puestos[j].codigo < lista_puestos[j+1].codigo:
                lista_puestos[j], lista_puestos[j+1] = lista_puestos[j+1], lista_puestos[j]

def ord_insercion():
    for i in range(1, len(lista_puestos)):
        clave = lista_puestos[i]
        j = i - 1
        while j >= 0 and lista_puestos[j].sueldo < clave.sueldo:
            lista_puestos[j + 1] = lista_puestos[j]
            j -= 1
        lista_puestos[j + 1] = clave

def ord_seleccion(): 
    n = len(lista_puestos)
    for i in range(n):
        idx_max = i
        for j in range(i + 1, n):
            inv_j = lista_puestos[j].plazasRequeridas * lista_puestos[j].sueldo
            inv_max = lista_puestos[idx_max].plazasRequeridas * lista_puestos[idx_max].sueldo
            if inv_j > inv_max:
                idx_max = j
        lista_puestos[i], lista_puestos[idx_max] = lista_puestos[idx_max], lista_puestos[i]


def AgregaPuesto():
    c = int(input("Ingrese codigo: "))
    d = input("Ingrese descripcion: ")
    a = input("Ingrese area: ")
    
    if len(d) < 3 or len(a) < 3 or c <= 0:
        print("Datos invalidos (texto min 3 letras, num > 0)")
        return
    
    for p in lista_puestos:
        if p.codigo == c or p.descripcion == d or p.areaSolicitante == a:
            print("Los datos ya existem")
            return
            
    pl = int(input("Plazas requeridas: "))
    s = float(input("Sueldo: "))
    if pl <= 0 or s <= 0:
        print("Error, los valores numericos deben ser mayores a 0")
        return
        
    lista_puestos.append(PuestoTrabajo(c, d, a, pl, s))
    print("Puesto registrado correctamente")

def MostrarTodo():
    print("\n--- TODOS LOS PUESTOS ---")
    if not lista_puestos:
        print("Lista vacia")
    else:
        for x in lista_puestos:
            print(x)

def BorraPuesto():
    if not lista_puestos: return
    cod_buscado = int(input("Ingrese codigo a borrar: "))
    
    ord_burbuja() 
    
    for i in range(len(lista_puestos)):
        if lista_puestos[i].codigo == cod_buscado:
            del lista_puestos[i]
            print("Puesto eliminado con éxito.")
            return
    print("No se encontró el codigo.")

def BuscaSueldo():
    if not lista_puestos: return
    ord_insercion() 
    
    s_buscado = float(input("Ingrese sueldo a buscar: "))
    idx = BusqBinRecursiva(lista_puestos, 0, len(lista_puestos)-1, s_buscado)
    
    if idx != -1:
        print("Resultado(s) de busqueda binaria:")

        print(lista_puestos[idx])
        t = idx - 1
        while t >= 0 and lista_puestos[t].sueldo == s_buscado:
            print(lista_puestos[t]); t -= 1
        t = idx + 1
        while t < len(lista_puestos) and lista_puestos[t].sueldo == s_buscado:
            print(lista_puestos[t]); t += 1
    else:
        print("Sueldo no encontrado.")

def PuestosAContratar():
    if not lista_puestos: return
    presupuesto = float(input("Ingrese monto total para inversion: "))
    
    ord_seleccion() 
    
    print("\n--- Puestos que se pueden contratar ---")
    acumulado = 0
    for p in lista_puestos:
        costo_total = p.plazasRequeridas * p.sueldo
        if acumulado + costo_total <= presupuesto:
            print(f"{p} | Costo Puesto: {costo_total}")
            acumulado += costo_total
    print(f"Inversion final utilizada: {acumulado}")

def main():
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1 - Agrega Puesto")
        print("2 - Mostrar Todo")
        print("3 - Borrar Puesto")
        print("4 - Buscar Sueldo")
        print("5 - Puestos a contratar")
        print("6 - Salir")
        
        op = input("Seleccione una opcion: ")
        
        if op == "1": AgregaPuesto()
        elif op == "2": MostrarTodo()
        elif op == "3": BorraPuesto()
        elif op == "4": BuscaSueldo()
        elif op == "5": PuestosAContratar()
        elif op == "6": 
            print("Saliendo del programa...")
            break
        else:
            print("Opcion no valida.")

if __name__ == "__main__":
    main()