# Task 1: Find the output with detailed explanation

a, b, c = 10, -3, -5

print("a>b :", a > b)      # True
print("a<c :", a < c)      # False
print("c<b :", c < b)      # True
print("a<b :", a < b)      # False

result = ((not (not(a > b) or (a < c)) and (a > b)) and (c < b)
          or not(a < c) and (a < b))

print("Final Output :", result)


# Task 2: Swap two numbers without using a 3rd variable and without a,b=b,a

a = 5
b = 10

print("\nBefore swapping:")
print("a =", a)
print("b =", b)

a = a + b
b = a - b
a = a - b

print("\nAfter swapping:")
print("a =", a)
print("b =", b)