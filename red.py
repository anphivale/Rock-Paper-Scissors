person = ('Катя', 24)
blue = (0, 0, 120)

students = ("Витя", "Толя", "Саша", "Алексей")
print(students[2])

full_name = ("Костя", "Новиков")
first_name = full_name[0]
print(first_name)

students = ("Витя", "Толя", "Саша", "Алексей")
full_name = ("Костя", "Новиков")
total = students + full_name
print(total)

SPB = (59.93, 30.31)

Moscow = (55.75, 37.61)
Novosib = (55.03, 82.92)
Vladivostok = (43.11, 131.88)

total = ["SPB", "Moscow", "Novosib", "Vladivostok"]

print(total)

x = set()

set_example = {"val1", "val2", "val3"}
print(set_example)

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

result = set1.union(set2)
print(result)

inter_result = set1.intersection(set2)
print(inter_result)

dif_result = set2.difference(set1)
print(dif_result)

my_set = {1, 2, 3}
my_set.add(4)
print(my_set)

my_set.remove(2)
print(my_set)


my_fruits = {"яблоко", "банан", "апельсин", "киви"}
katya = {"виноград", "лимон", "киви", "банан"}

total = my_fruits.union(katya)
print(total)
total2 = my_fruits.intersection(katya)
print(total2)

