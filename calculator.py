import art

def add(n1, n2):
    return n1 + n2


def substraction(n1, n2):
    return n1 - n2


def multiplication(n1, n2):
    return n1 * n2


def divition(n1, n2):
    return n1 / n2


operations= {
    "+" : add,
    "-" :  substraction,
    "*" :  multiplication,
    "/"  : divition,
}
# print(operation["*"](4,5))
def calculator():
    print(art.logo)
    should_accumulate = True
    num1 = float(input("What is your first no?: "))


    while should_accumulate:


        for symbol in operations:
            print(symbol)
        operation_symbol = input("Pick an operation: ")
        num2 = float(input("What is your second nooo? :"))
        answer = operations[operation_symbol](num1, num2)

        print(f"{num1} {operation_symbol} {num2}= {answer}")

        choice = input(f"Type 'y' too continue calculating with {answer}, or type 'n' to countinue calculating wiyh{answer}")

        if choice == "y":
            num1 = answer
        else:
            should_accumulate = False
            print("\n" *20)
            calculator()


calculator()

