# Input three values
a = int(input("Enter first value: "))
b = int(input("Enter second value: "))
c = int(input("Enter third value: "))

print("Before swapping:")
print("a =", a, "b =", b, "c =", c)

# Swapping values (cyclic swap)
a, b, c = c, a, b

print("After swapping:")
print("a =", a, "b =", b, "c =", c)
