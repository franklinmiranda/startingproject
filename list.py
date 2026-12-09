n_list = ["1", "2", "3", "4"]

print(n_list[0])
print(n_list[-1])

print(n_list[1:2])

print(n_list[1:4])

n_list[1] = "5"

print(n_list[1])

print(n_list)

n_list.append("6")

print(n_list)

n_list.insert(1, "8")

print(n_list)

n_list.remove("1")

print(n_list)

n_list.pop()

print(n_list)

print(len(n_list))

print("1" in n_list)

m_list = ["123", "2133", "123123"]

n_list.extend(m_list)

print(n_list)

n_list.sort()

print(n_list)

n_list.reverse()

print(n_list)

n_list.pop(1)

print(n_list)