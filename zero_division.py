try:
    osztando = 10
    oszto = int(input(f"mennyivel osszam el a {osztando}-es számot"))
    print(f"a két szám osztásának eredménye: {osztando / oszto}")
except ZeroDivisionError:
    print(" ZeroDivision: nullával nem osztunk")
except ValueError:
    print("ValueError: nem számot adtál meg")