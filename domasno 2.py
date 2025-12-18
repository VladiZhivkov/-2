n = int(input("Broi nizove"))
strings = []
for _ in range(n):
    s = input("Niz")
    strings.append(s)

avg_length = sum(len(s) for s in strings) / n
print(avg_length)