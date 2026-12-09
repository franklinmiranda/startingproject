sum = 58

if sum > 10 and sum < 100:
    print(f"{sum}")

sum = 10

if sum > 15 or sum < 5:
    print(f"{sum}")

if not sum > 15:
    print(f"{sum}")

if sum != 15:
    print(sum)

adder = 15

subtracter = 19

if sum == 10 and adder == 15 and subtracter == 19:
    print(f"{sum} and {adder} and {subtracter}")

if sum == 10 and adder == 15 or subtracter == 20:
    print(f"subtracter is {subtracter}")

if not sum == 15:
    print(f"{sum} is equal to 10")

n = 1

while n < 10:
    print(n)
    n += 1

all_fruits = ["apple", "banana", "grape"]

for fruit in all_fruits:
    print(fruit)

print(all_fruits[0])

all_fruits.append("orange")

print(all_fruits)

all_fruits.insert(1, "kiwi")

print(all_fruits)

all_fruits.remove("apple")

print(all_fruits)

print(len(all_fruits))

print("apple" in all_fruits)

all_fruits[1] = "pear"

print(all_fruits)

last_item = all_fruits.pop()

print(last_item)
