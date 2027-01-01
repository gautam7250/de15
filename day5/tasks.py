#1

l = [1,2,3,4,5,6]
a = []
for i in l:
    if i % 2 == 0:
        a.append(i)
    else:
        pass
print('even numbers : ', a)

#2

l = [1,2,3,4,5,6]

def largest_number(l):
    l.sort()
    return l[-1]
print(largest_number(l))

#3

l = [1,2,2,3,3]

print(l.sort())

#4

s = "a b a c a"
l = list(s.split(' '))
 
d = {}     

for i in l:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
print(d)

#5 #Write a function that divides two numbers and handles division by zero.

a = 10
b= 0

def divide_numbers(a, b):
    try:
        res = a/b
        return res
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

print(divide_numbers(a, b))
