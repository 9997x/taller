import random

alfabeto = set()
alfabeto_temporal = list()
lenguaje = list()
while True:
      
    print("Debes escoger una opcion para continuar ")
    print("1. Agregar simbolos al alfabeto ")
    print("2. Mirar la cadena generada a partir del alfabeto que definiste ")
    print("3. Definir un lenguaje ")
    print("4. Verificar pertenencia ")
    print("5. Salir ")
    opcion = int(input(" "))


    match opcion:

        case 1:

            alfabeto_simbolo = (input("Agrega tu elemento al alfabeto: "))
            if len(alfabeto_simbolo) == 1:
                                                  alfabeto.add(alfabeto_simbolo)
            else:
                    print("Solo puedes agregar un simbolo al alfabeto ")
            while True:
               
                respuesta_usuario = input("Desea seguir agregando elementos? ")
                condicion = (respuesta_usuario.lower() == "si")
                if condicion:
                            alfabeto_simbolo = (input("Agrega tu elemento al alfabeto"))
                            if len(alfabeto_simbolo) == 1:
                                  alfabeto.add(alfabeto_simbolo)
                            else:
                                  print("Solo puedes agregar un simbolo al alfabeto")
                else:
                    print(f"Σ = {alfabeto} ")
                    alfabeto_temporal = list(alfabeto)
                    break
        case 2:
                simbolo = ""
                tamaño_bucle = int(input("Escoge cuantos elementos aleatorios deseas"))
                if len(alfabeto_temporal) == 0:
                    print("Te saltaste una opcion debes primero agregar elementos al alfabeto, escoge la opcion 1 ")
                    continue
                    
                for i in range(tamaño_bucle):
                    simbolo += random.choice(alfabeto_temporal)
                    
                print(f"La cadena generada fue {simbolo} y su tamaño fue de: " + str(len(simbolo)))
        case 3:
                
                lenguaje.append(input("Digite el elemento que tendra la cadena "))

                while True:
                      
                      respuesta_usuario = input("Desea continuar agregando elementos al Lenguaje? ")
                      condicion = (respuesta_usuario.lower() == "si")
                      if condicion: 
                            lenguaje.append(input("Agrege su nuevo elemento "))
                      else: 
                            print(f"Su lenguaje finalmente quedo asi L = {lenguaje} ")
                            break
          

                
        case 4:
                    comparacion = ""
                    comparacion = str(input("Digite una cadena para verificar si existe en su lenguaje "))
                    if comparacion in lenguaje:
                         print(f"El elemento '{comparacion}' si pertenece al lenguaje ")
                    else:
                            print(f"El elemento '{comparacion}' no pertenece al lenguaje ")
                                                        
                           
        case 5:
                    print("Saliendo del programa ")
                    break

                                    


                
                

        
        
    
        
