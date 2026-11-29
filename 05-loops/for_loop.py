total = 0
even_total = 0

for i in range(1, 101):
    print(i)
    total += i
    if i % 2 == 0:
        even_total += i

print("Sum:", total)
print("Sum of even numbers:", even_total)