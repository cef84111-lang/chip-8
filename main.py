""" memory est le nom donnée à une variable qui stocke une valeure
le type de la valeur est une liste
"""
memory = [0] * 4096

var1 = 0x6A
var2 = 0x34

print(hex( var1 - var2 )) # Résultat en base 16


var3 = (0x6A10 & 0x0F00) >> 8

"""

0110 1010 0001 0000
0000 1111 0000 0000
-------------------
0000 1010 0000 0000

0    A    0    0

"""

stack =[]
stack.append(['Emma', 'Ryan'])
print(stack)

last_opcode = stack.pop()
print(last_opcode)
print(stack)



def age_checker(age: int) -> None:
    age = int(input("Quel est ton âge : "))
    if age >= 18:
        print('Tu est majeur')
    elif age > 0:
        print('Tu est mineur')
    else:
        print('Age incorrect')
    return age
        
age_checker(0)

