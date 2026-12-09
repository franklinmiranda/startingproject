def my_function():
    print("Hello")
    name = input("What is your name: ")
    print(f"Hello {name}")

my_function()

def new_function(n, m):
    print("Hello")
    name = input("What is your name: ")
    print(f"Hello {name}. Are you {n + m} years old?")

new_function(28, 0)

my_function()


def new_func(a, b, c):
    return a + b + c

print(new_func(1, 3, 5))


n = 10

def my_func(n):
    print(n)

print(n)

my_func(5)


def summer(a, b):
    return a + b

print(summer(b=10, a=5))


n = 100

if n > 50:
    print(n)

def sum_tester(n):
    if n > 50:
        print("n is greater")
    else:
        print(f"{n}")

sum_tester(100)

def tester(name):
    name = input("What is your name: ")

    if name == "Franklin":
        print(f"Hello {name}")
    elif name == "Anna":
        print(f"Hello {name}")
    else:
        print("Name not accepted")

tester("John")
tester("Franklin")
tester("Anna")

n = 50
m = 20

def tester(sum):
    if sum < n and sum > m:
        print(f"{sum} is between {n} and {m}")
    else:
        print(f"{sum} is not between {n} and {m}")

tester(30)
tester(10)
tester(100)








