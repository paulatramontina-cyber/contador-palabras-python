"""Pseudocodigo
Inicio del porgrama 
    //Paso 1: Solicitar entrada al usuario
    Mostrar mensaje: "por favor, ingrese una palabra:" 
   Definir variable palabra_ingresada con la lectrua de la entrada

   //Paso 2: Contar la cantidad de letras
   Definir la variable cantidad_letras y asignarle la longitud d pañabra_ingresada para eso sirve lenth(palabra_ingresada)

   //Paso 3: Mostrar al usuario el resultado
   Mostrar mensaje: "La palabra ingresada tiene", Cantidad_letras, "Letras"

Fin del programa """

#1. Solicitar al usuario que ingrese una palabra

palabra_ingresada = input("Por favor, ingrese una palabra: ")

#2. Contaríamos la cantidad de letras en la palabra imgresada 

cantidad_letras = len(palabra_ingresada)

#3. Mostraemos al usuario la cantidad de letras que tiene la palabra ingresada

print("La palabra ingresada tiene", cantidad_letras, "letras")


