A = [0.2, 0.5, 0.7, 1.0]
B = [0.6, 0.4, 0.8, 0.3]

# 1. Union (max operator)
union = [max(a, b) for a, b in zip(A, B)]

# 2. Intersection (min operator)
intersection = [min(a, b) for a, b in zip(A, B)]

# 3. Complement (1 - A)
complement_A = [1 - a for a in A]
complement_B = [1 - b for b in B]

# 4. Algebraic Sum: A + B - (A * B)
algebraic_sum = [a + b - (a * b) for a, b in zip(A, B)]

# 5. Algebraic Product: A * B
algebraic_product = [a * b for a, b in zip(A, B)]

# 6. Cartesian Product: min(a, b) for each element in A and B
cartesian_product = [[min(a, b) for b in B] for a in A]

# Display results
print("Fuzzy Set A:", A)
print("Fuzzy Set B:", B)
print("\n1. Union (max):", union)
print("2. Intersection (min):", intersection)
print("3. Complement of A:", complement_A)
print("   Complement of B:", complement_B)
print("4. Algebraic Sum:", algebraic_sum)
print("5. Algebraic Product:", algebraic_product)
print("6. Cartesian Product:")
for row in cartesian_product:
    print(row)