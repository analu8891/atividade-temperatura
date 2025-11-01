def fahrenheit_para_celsius(f):
    return (f -  32) * 5 / 9

def celsius_para_fahrenheit(c):
    return (c * 9 / 5) + 32

def main():
    print("Programa transforma fahrenheit em celsius.")
    fahrenheit = float(input("Temperatura em fahrenheit: "))
    celsius = fahrenheit_para_celsius(fahrenheit)
    print(f"A temp em fah{fahrenheit} em C° é:{celsius:.2f}")

    print()  # linha em branco só pra deixar mais bonito

    print("Programa tranforma celsius em fahrenheit")
    celsius1 = float(input("Digite a temperatura em celsius."))
    fahrenheit1 = celsius_para_fahrenheit(celsius1)
    print(f"A temp em C°{celsius1} para fah{fahrenheit1:.2f}")

if __name__ == "__main__":
    main()
