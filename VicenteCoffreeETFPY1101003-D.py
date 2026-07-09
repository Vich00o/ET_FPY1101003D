juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],

}
inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}
def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        try:
            opc = int(input("¿Que opcion del menu desea seleccionar?"))
            if opc > 6 or opc < 1:
                raise ValueError
            else:
                return opc
        except ValueError:
            print ("Escriba un caracter de tipo entero positivo")

def val_codigo(codigo):
    return codigo.strip() != ""
def val_titulo(titulo):
    return titulo.strip() != ""
def val_plataforma(plataforma):
    return plataforma.strip() != ""
def val_genero(genero):
    return genero.strip() != ""
def val_clasificacion(clasificacion):
    return clasificacion in "E" or "T" or "M"
def val_multiplayer(multiplayer):
    return multiplayer == "s" or "S" or "n" or "N"
def val_editor(editor):
    return editor.strip() != ""
def val_precio(precio):
    return precio > 0
def val_stock (stock):
    return stock >= 0
val = True
if not val_codigo:
    val == False
if not val_titulo:
    val == False
if not val_plataforma:
    val == False
if not val_genero:
    val == False
if not val_clasificacion:
    val == False
if not val_multiplayer:
    val == False
if not val_editor:
    val==False
if not val_precio:
    val == False
if not val_stock:
    val == False












def stock_plataforma (plataforma):
    total_stock = 0
    for clave in juegos:
        if juegos[clave][1].lower()==plataforma.lower():
            total_stock = total_stock+inventario[clave][1]
    print (f"El total de stock disponibles es: {total_stock}")

def busqueda_precio(p_min, p_max):
    print ("")







def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer,
editor, precio, stock):
    print ("")





def programa_principal ():
    while True:
        menu()
        opcion = leer_opcion()
        match opcion:
            case 1:
                plataforma = input ("Ingrese plataforma a consultar : ")
                stock_plataforma(plataforma)
            case 6:
                print ("Programa finalizado.")
                break

programa_principal()