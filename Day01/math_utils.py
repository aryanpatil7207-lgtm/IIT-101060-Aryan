
import math

def cube(side):
    return side ** 3

def cuboid(length, width, height):
    return length * width * height

def sphere(radius):
    return (4/3) * math.pi * radius ** 3

def cylinder(radius, height):
    return math.pi * radius ** 2 * height

def cone(radius, height):
    return (1/3) * math.pi * radius ** 2 * height

def pyramid(base, height):
    return (1/3) * base ** 2 * height
