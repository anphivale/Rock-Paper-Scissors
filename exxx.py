import random

colors = ("red", "green", "blue")
print(colors[0])


#множества
items = {1, 2, 2, 3, 3, 3}
print(items)

#словарь
items_2 = {
    1: "student_1",
    2: "student_1",
    3: "student_1",
}

fruits = {"banana", "apple", "mango"}
fruits.add("orange")
fruits.remove("banana")
print(fruits)

animals = ["cat", "dog", "fox"]
for i in animals:
    print(i)


cub_1 = random.randint(1, 6) #2
cub_2 = random.randint(1, 6) #3

while cub_1 != 1 and cub_2 != 1:
    print("не то значение")
    cub_1 = random.randint(1, 6)
    cub_2 = random.randint(1, 6)
print("Змеиные глаза")



