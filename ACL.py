while True:
    print("\n-------------------------------------------")
    print("NetOps Regional S.A. - Auditoría de Red")
    print("Script desarrollado por:")
    print("Héctor Moisés Araujo Bastidas")
    print("Héctor Santiago Orellana Gacitua")
    print("-------------------------------------------")
    x = int(input("Ingrese el número de la ACL (Ej = 1 - 2699): "))
    if x in range (0,100):
        print("Esta es una ACL estandar")
        z = input("Desea continuar? S/N:")
        if z.lower() in ["si","s"]:
            print("")
        elif z.lower() in ["no","n"]:
            print("Terminando Programa")
            break
    elif x in range(1300,2000):
        print("Esta es una ACL estandar")
        z = input("Desea continuar? S/N:")
        if z.lower() in ["si","s"]:
            print("")
        elif z.lower() in ["no","n"]:
            print("Terminando Programa")
            break
    elif x in range(99,200):
        print("Esta es una ACL Extendida")
        z = input("Desea continuar? S/N:")
        if z.lower() in ["si","s"]:
            print("")
        elif z.lower() in ["no","n"]:
            print("Terminando Programa")
            break
    elif x in range(2000,2700):
        print("Esta es una ACL Extendida")
        z = input("Desea continuar? S/N:")
        if z.lower() in ["si","s"]:
            print("")
        elif z.lower() in ["no","n"]:
            print("Terminando Programa")
            break
    else:
        print("ACL erronea")