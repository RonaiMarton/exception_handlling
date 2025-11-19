while True:
    try:
        num = 10
        int(input(f"enter a number that {num} will get devided by \n"))
        break
    except ValueError as e:
        print(e)
    except ZeroDivisionError as e:
        print(e)