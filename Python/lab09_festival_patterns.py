# Pattern 1: Star Triangle (Right-Angled)
n1 = int(input("Enter the number of rows: "))
print("Pattern 1: Star Triangle")
print("-" * 32)
for i in range(1, n1 + 1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

print()

# Pattern 2: Number Triangle
n2 = int(input("Enter the number of rows: "))
print("Pattern 2: Number Triangle")
print("-" * 32)
for i in range(1, n2 + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

print()

# Pattern 3: Inverted Star Triangle
n3 = int(input("Enter the number of rows: "))
print("Pattern 3: Inverted Star Triangle")
print("-" * 32)
for i in range(n3, 0, -1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

print()

# Pattern 4: Pyramid (Centered Triangle)
n4 = int(input("Enter the number of rows: "))
print("Pattern 4: Pyramid")
print("-" * 32)
for i in range(1, n4 + 1):
    for space in range(n4 - i):
        print(" ", end="")
    for star in range(1, i + 1):
        print("*", end=" ")
    print()
    