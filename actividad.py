import os
os.system("cls")

flag = True

suma = 0

try:
    while flag:
        print("====MENÚ====")
        print(f"1.contar del 1 al N")
        print(f"2.Mostrar números pares")
        print(f"3.Tabla de multiplicar")
        print(f"4.Salir")
        menu = int(input("\nIngrese una opcion\n"))
        while menu >= 5 or menu <= 0:
            print("El valor ingresado no es valido.")
            print("====MENÚ====")
            print(f"1.contar del 1 al N")
            print(f"2.Mostrar números pares")
            print(f"3.Tabla de multiplicar")
            print(f"4.Salir")
            menu = int(input("\nIngrese una opcion\n"))
        if menu == 1:
            num = int(input("\nIngrese un numero:\n"))
            for x in range(1,num +1):
                suma = suma + 1
                print(f"{suma}")
        elif menu == 2:
            num2 = int(input("\nIngrese un numero:\n"))
            for x in range(1,num2 +1):
                if x % 2 == 0:
                    print(f"{x}")
        elif menu == 3:
            num3 = int(input("Ingrese un numero:\n"))
            for x in range (1,11):
                multiplicacion = num3 * x
                print(f"{num3} x {x} = {multiplicacion}")
        elif menu == 4:
            print("Hasta la programiproxima.")
            flag = False
    
except:
    print("No es valido")
