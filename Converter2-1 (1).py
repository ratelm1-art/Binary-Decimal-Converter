import random

def bitodec(binary):
    decimal = 0
    po = len(binary) - 1

    for bit in binary:
        if bit == '1':
            decimal += 2 ** po
        po -= 1

    return decimal

def dectobi(decimal):
    binary = ""

    while decimal > 0:
        binary = str(decimal % 2) + binary
        decimal //= 2

    return binary

while True:
    print("Press 1 to randomly input a Decimal number between 0-15")
    print("Press 2 to input a Binary number between 0-1111")
    print("Press q to quit")

    c = input("Enter your choice: ")

    if c == '1':
        decimal = random.randint(0, 15)
        binary = dectobi(decimal)
        print(f"The user input a Decimal number {decimal}, after conversion, the corresponding Binary number is {binary}")
    elif c == '2':
        binary = input("Enter the binary number: ")
        decimal = bitodec(binary)
        print(f"The user input a Binary number {binary}, after conversion, the corresponding Decimal number is {decimal}")
    elif c == 'q':
        print("Bye Bye!")
        break
    else:
        print("Invalid choice. Please try again.")