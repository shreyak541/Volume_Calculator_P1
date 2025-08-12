import math

def volume_cube(side):
    return side ** 3

def volume_cuboid(length, width, height):
    return length * width * height

def volume_sphere(radius):
    return (4/3) * math.pi * radius ** 3

def volume_cylinder(radius, height):
    return math.pi * radius ** 2 * height

def volume_cone(radius, height):
    return (1/3) * math.pi * radius ** 2 * height

print("                      Volume Calculator                     ")
print("------------------------------------------------------------")
print("\n1. Cube")
print("2. Cuboid")
print("3. Sphere")
print("4. Cylinder")
print("5. Cone")

choice = int(input("Enter your choice (1–5): "))

if choice == 1:
    s = float(input("Enter side of cube: "))
    print("Volume of Cube is:", volume_cube(s))

elif choice == 2:
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    h = float(input("Enter height: "))
    print("Volume of Cuboid is:", volume_cuboid(l, w, h))

elif choice == 3:
    r = float(input("Enter radius of sphere: "))
    print("Volume of Sphere is:", volume_sphere(r))

elif choice == 4:
    r = float(input("Enter radius of cylinder: "))
    h = float(input("Enter height: "))
    print("Volume of Cylinder is:", volume_cylinder(r, h))

elif choice == 5:
    r = float(input("Enter radius of cone: "))
    h = float(input("Enter height: "))
    print("Volume of Cone is:", volume_cone(r, h))

else:
    print("Invalid choice! Please enter a number between 1 and 5.")
