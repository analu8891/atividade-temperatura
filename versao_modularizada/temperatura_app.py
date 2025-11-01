

from conversoes import fahrenheit_para_celsius, celsius_para_fahrenheit

def main():
    print("Programa transforma fahrenheit em celsius.")
    fahrenheit = float(input("Temperatura em fahrenheit: "))
    celsius = fahrenheit_para_celsius(fahrenheit)
    print(f"A temp em fah{fahrenheit} em C° é:{celsius:.2f}")

    print()  

    print("Programa tranforma celsius em fahrenheit")
    celsius1 = float(input("Digite a temperatura em celsius: "))
    fahrenheit1 = celsius_para_fahrenheit(celsius1)
    print(f"A temp em C°{celsius1} para fah{fahrenheit1:.2f}")

if __name__ == "__main__":
    main()
