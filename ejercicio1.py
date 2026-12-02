lista_canciones=[]

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar canción")
    print("2. Buscar canción")
    print("3. Eliminar canción")
    print("4. Actualizar favoritas")
    print("5. Mostrar canciones")
    print("6. Salir")
    print("=============================== ")


def leer_opcion():
    opcion_seleccionada=0
    while opcion_seleccionada <1 or opcion_seleccionada >6:
        try:
            opcion_seleccionada = int(input("Ingrese una opcion: "))
            if opcion_seleccionada <1 or opcion_seleccionada >6:
                print("Error: ingrese una opcion entre 1 y 6.")
        except ValueError:
            print("Error: debe ingresar un numero entero")
            opcion_seleccionada=0
    return opcion_seleccionada


def validar_titulo(titulo_cancion):
    if titulo_cancion.strip() != "":
        return True
    else:
        return False

def validar_duracion(duracion_cancion):
    if duracion_cancion>0:
        return True
    else:
        return False

def validar_reproducciones(cantidad_reproducciones):
    if cantidad_reproducciones>=0:
            return True
    else:
            return False

def agregar_cancion(lista_canciones):
     titulo_cancion=int(input("Ingrese el titulo de la cancion:"))
     if not validar_titulo(titulo_cancion):
          print("Error: el titulo no puede estar vacio")
     else:
          try:
               duracion_cancion = int(input("ingrese la duracion en segundos: "))
               if not validar_duracion(duracion_cancion):
                    print("error: la duracion debe ser mayor que 0")
               else:
                    try:
                         cantidad_reproducciones =int(input("Ingrese la cantidad de reproducciones: "))
                         if not validar_reproducciones(cantidad_reproducciones):
                              print("error: las reproducciones no pueden ser negativas")
                         else:
                              nueva_cancion= {
                                   "titulo": titulo_cancion,
                                   "duracion": duracion_cancion,
                                   "reproducciones": cantidad_reproducciones,
                                   "favorita": False
                              }
                              lista_canciones.append(nueva_cancion)
                              print("Cancion registrada correctamente")
                    except ValueError:
                         print("error: la duracion de las reproducciones deben ser un numero entero")
          except ValueError:
               print("Error: la duracion debe ser un numero entero")


def buscar_cancion(lista_canciones, titulo_buscar):
     posicion_cancion= -1
     for indice_cancion in range(len(lista_canciones)):
          if lista_canciones[indice_cancion]["titulo"]== titulo_buscar:
               posicion_cancion=indice_cancion
     return posicion_cancion


def mostrar_cancion(lista_canciones, posicion_Cancion):
     if posicion_Cancion != -1:
       print("\n===CANCION ENCONTRADA===")
       print("Titulo:", lista_canciones[posicion_Cancion]["titulo"])
       print("Duracion:", lista_canciones[posicion_Cancion]["duracion"])
       print("Reproducciones:", lista_canciones[posicion_Cancion]["reproducciones"])
       if lista_canciones[posicion_Cancion]["favorita"]:
            print("Estado: FAVORITA")
       else:
          print("Estado: NO FAVORITA")
     else:
          print("La cancion no se encuentra registrada")


def eliminar_cancion(lista_canciones):
     titulo_buscar= input("Ingrese el titulo de la cancion que desea eliminar: ")
     posicion_cancion=buscar_cancion(lista_canciones, titulo_buscar)
     if posicion_cancion != -1:
          lista_canciones.pop(posicion_cancion)
          print("Cancion eliminada correctamente")
     else:
          print("La cancion '" + titulo_buscar + "' no se encuentra registrada")



def actualizar_favoritas(lista_canciones):
     for cancion_actual in lista_canciones:
          if cancion_actual["reproducciones"]>=100:
               cancion_actual["favorita"]=True
          else:
               cancion_actual["favorita"]=False
     print("Canciones favoritas actualizadas correctamente")


def mostrar_canciones(lista_canciones):
     actualizar_favoritas(lista_canciones)
     print("\n=== LISTA DE CANCIONES ===")
     if len(lista_canciones)==0:
          print("No hay canciones registradas")
     else:
          for cancion_actual in lista_canciones:
               print("\nTitulo:", cancion_actual["titulo"])
               print("Duracion:", cancion_actual["duracion"])
               print("Reproducciones:", cancion_actual["reproducciones"])
               if cancion_actual["favorita"]:
                    print("Estado: FAVORITA")
               else:
                    print("Estado: NO FAVORITA")
               print("********************************************")


opcion_selecionada=0
while opcion_selecionada !=6:
     mostrar_menu()
     opcion_selecionada=leer_opcion()
     if opcion_selecionada==1:
          agregar_cancion(lista_canciones)
     elif opcion_selecionada==2:
          titulo_buscar= input("ingrese el titulo de la cancion que desea buscar: ")
          posicion_cancion=buscar_cancion(lista_canciones, titulo_buscar)
          mostrar_cancion(lista_canciones, posicion_cancion)
     elif opcion_selecionada==3:
          eliminar_cancion(lista_canciones)
     elif opcion_selecionada ==4:
          actualizar_favoritas(lista_canciones)
     elif opcion_selecionada==5:
          mostrar_canciones(lista_canciones)
     elif opcion_selecionada==6:
          print("Gracias por usar el sistema. Vuelva Pronto")
