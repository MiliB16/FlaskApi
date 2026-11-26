def add(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2


operations = {
    "1" : ("+", add),
    "2" : ("-", sub)
}

while True:
    print("\n Select operations:")
    for key , (symbol, _) in operations.items():
        print(f"{key}.{symbol}")
    print("q. Quit")

    sel = input("Your choice: ").strip().lower()

    if sel == "q":
        print("Bye")
        break
    if sel not in operations:
        print("invalid choice")
        break
    try:
        n1 = int(input("Entre first number:"))
        n2 = int(input("Entre second number:"))
        symbol , func = operations[sel] 
        print(f"{n1} {symbol} {n2} = {func(n1,n2)}")
    except ValueError:
        print("please entre a valid number")
    except ZeroDivisionError:
        print("Cannot be divided by Zero")