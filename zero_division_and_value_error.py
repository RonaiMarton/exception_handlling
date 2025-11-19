try:
    osztando = 10
    oszto = int(input(f"mennyivel osszam el a {osztando}-es számot"))
    print(f"a két szám osztásának eredménye: {osztando / oszto}")
except ZeroDivisionError as e:
    print(e)
    print(" ZeroDivision: nullával nem osztunk")
except ValueError as e:
    print(e)
    print("ValueError: nem számot adtál meg")