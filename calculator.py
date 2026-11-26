def add(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2

print("Please select operation \n"
      "1. Add\n"
      "2. Subtract\n")

sel = int(input("Select operation (1-2):"))
n1 = int(input("Entre first number:"))
n2 = int(input("Entre second number:"))

if sel == 1:
    print(n1, "+", n2, "=", add(n1, n2))
elif sel == 2:
    print(n1, "-", n2, "=", sub(n1, n2))
else:
    print("Invalid input")