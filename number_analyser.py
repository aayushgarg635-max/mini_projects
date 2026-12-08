
def analyze_number(num):
    if num > 0:
        print("Positive Number")
    elif num < 0:
        print("Negative Number")
    else:
        print("Zero")

    if num % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

    print("Square:", num ** 2)
    print("Cube:", num ** 3)


print("===== NUMBER ANALYZER =====")

while True:
    number = int(input("\nEnter a number (0 to exit): "))

    if number == 0:
        print("Thank you for using Number Analyzer!")
        break

    analyze_number(number)


