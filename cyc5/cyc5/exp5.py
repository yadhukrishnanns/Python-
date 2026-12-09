
from graphics import rectangle

print("Rectangle Area:", rectangle.area(10, 5))
print("Rectangle Perimeter:", rectangle.perimeter(10, 5))


from graphics.circle import area as circle_area, perimeter as circle_perimeter

print("\nCircle Area:", round(circle_area(7), 2))
print("Circle Perimeter:", round(circle_perimeter(7), 2))


from graphics._3D_graphics.cuboid import *

print("\nCuboid Surface Area:", area(2, 3, 4))
print("Cuboid Perimeter:", perimeter(2, 3, 4))


import graphics._3D_graphics.sphere as sp

print("\nSphere Surface Area:", round(sp.area(5), 2))
print("Sphere Circumference:", round(sp.perimeter(5), 2))
