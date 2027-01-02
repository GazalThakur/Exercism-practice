def is_valid_triangle(sides):
    #making sure all sides are positive and satisfy the triangle inequality
    return (min(sides)>0) and (sum(sides) - max(sides) > max(sides))    
    

def equilateral(sides):
    a,b,c=sides
    return is_valid_triangle(sides) and a==b==c


def isosceles(sides):
    a,b,c=sides
    return is_valid_triangle(sides) and (a==b or b==c or c==a)


def scalene(sides):
    a,b,c=sides
    return is_valid_triangle(sides) and (a!=b and b!=c and c!=a)