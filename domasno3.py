n = int(input("Брой числа= "))

nums = []
for _ in range(n):
    x = int(input("число"))
    nums.append(x)

print(sum(x*x for x in nums))