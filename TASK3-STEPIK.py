"""

Напишите функцию is_valid_triangle(side1, side2, side3), 
которая принимает в качестве аргументов три натуральных числа, 
и возвращает значение True, если существует невырожденный треугольник со 
сторонами side1, side2, side3, или False в противном случае.

"""

def is_valid_triangle(side1: int, side2: int, side3: int) -> bool:
    if (side1 + side2 > side3) and (side2 + side3 > side1) and (side3 + side1 > side2):
        return True
    return False

print(is_valid_triangle(2, 2, 2)) # True
print(is_valid_triangle(2, 3, 10)) # False
print(is_valid_triangle(3, 4, 5)) # True
print(is_valid_triangle(10, 11, 12)) # True
print(is_valid_triangle(12, 10, 2)) # False
print(is_valid_triangle(100, 1, 2)) # False