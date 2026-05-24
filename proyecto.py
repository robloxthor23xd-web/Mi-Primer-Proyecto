contraseña_correcta = 123
intentos = 3
for i in range(intentos):

    try:
        contraseña_usuario = int(input("Coloque su contraseña: "))
    except:
        print("ERROR!, debe escribir solo numeros...")
        continue

    if contraseña_usuario == contraseña_correcta:
         print("Bienvenido a su banca")
    else: 
         restantes = intentos -1 -i
         if restantes > 0:
            print("Clave incorrecta")
            print("Le quedan", restantes, "intentos")
         else:
            print("Clave incorrecta. Se bloqueo la cuenta")
