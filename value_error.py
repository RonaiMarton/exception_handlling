try:
    szam = int(input("adj meg egy számot \n"))
    print(f"{szam} négyzete: {szam ** 2}")
except ValueError:
    print("nem számot adtál meg")