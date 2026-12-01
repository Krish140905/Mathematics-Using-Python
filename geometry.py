# Mathematics Using Python
# Project 3: Geometry Calculator

import math

print("GEOMETRY CALCULATOR")

print("1. Area of Circle")
print("2. Area of Rectangle")
print("3. Area of Triangle")
print("4. Volume of Cube")
print("5. Volume of Sphere")
print("6. Volume of Cylinder")

choice = input("Choose operation (1-6): ")

if choice == "1":
    r = float(input("Enter radius: "))
    area = math.pi * r**2
    print("Area of Circle:", area)

elif choice == "2":
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    print("Area of Rectangle:", l * w)

elif choice == "3":
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    print("Area of Triangle:", 0.5 * b * h)

elif choice == "4":
    s = float(input("Enter side: "))
    print("Volume of Cube:", s**3)

elif choice == "5":
    r = float(input("Enter radius: "))
    volume = (4/3) * math.pi * r**3
    print("Volume of Sphere:", volume)

elif choice == "6":
    r = float(input("Enter radius: "))
    h = float(input("Enter height: "))
    volume = math.pi * r**2 * h
    print("Volume of Cylinder:", volume)

else:
    print("Invalid choice")
  
