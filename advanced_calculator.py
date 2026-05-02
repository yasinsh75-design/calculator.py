#Avalin code man
#Developer : Yasin
import math

def jam(a, b):
    return a + b

def taf(a, b):
    return a - b

def zarb(a, b):
    return a * b

def taghsim(a, b):
    if b == 0:
         return "Error! (divided by 0)"
    return a / b

def tavan(a, b):
    return math.pow(a, b)

def radical(a):
    return math.sqrt(a)

def bagimandeh(a, b):
    return a % b

def sinus(deg):
    return math.sin(math.radians(deg))

def cosinus(deg):
    return math.cos(math.radians(deg)) 

def factorial(n):
    return math.factorial(int(n))

# Menu Program
while True:    
    print("\n--- Welcome Yasin Calculator Mohandesi 🌹 ---")
    print("1.(+) 2.(-) 3.(*) 4.(/)")   
    print("5.power(^) 6.Radical 7.% ")
    print("8.sin 9.cos 10.Factorial (0 to exit)")
    
    choice = input("Enter choice(1-10): ")
    
    if choice == '0':
        break

    if choice in ['1', '2', '3', '4', '5', '7']:
        num1 = float(input("number 1: "))
        num2 = float(input("number 2: "))
        
        if choice == '1':
            print("Result:", jam(num1, num2))
        elif choice == '2':
            print("Result:", taf(num1, num2))
        elif choice == '3':
            print("Result:", zarb(num1, num2))
        elif choice == '4':
            print("Result:", taghsim(num1, num2))
        elif choice == '5':
            print("Result:", tavan(num1, num2))
        elif choice == "7":
            print("Result:", bagimandeh(num1, num2))
            
    elif choice in ['6', '8', '9', '10']:
        num = float(input("Enter number: "))
        if choice == '6':
            print("Result:", radical(num))        
        elif choice == '8':
            print("Result:", sinus(num))       
        elif choice == '9':
            print("Result:", cosinus(num))
        elif choice == '10':
            print("Result:", factorial(num))
    else:
        print("Invalid choice!")
