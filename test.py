class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "div/0"
        return a / b

def main():
    a = float(input())
    b = float(input())
    op = input()
    calc = Calculator()
    if op == "+":
        print(calc.add(a, b))
    elif op == "-":
        print(calc.subtract(a, b))
    elif op == "*":
        print(calc.multiply(a, b))
    elif op == "/":
        print(calc.divide(a, b))
    else:
        print("Invalid")

if __name__ == "__main__":
    main()