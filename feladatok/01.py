"""
Írj egy programot, ami a felhasználótól három egész számot számot kér be egyesével,
ezeket eltárolja egy listában, majd a képernyőre kiírja a lista tartalmát! 
Ha a felhasználó nem számot ad meg, kapjon hibaüzenetet, és ismétlődjön meg a bekérés!
"""
while True:
    try:
        numbers = []

        num1 = int(input("enter a number"))
        num2 = int(input("enter a number"))
        num3 = int(input("enter a number"))

        numbers.append(num1)
        numbers.append(num2)
        numbers.append(num3)

        print(numbers)
        break
    except ValueError as e:
        print(e)
