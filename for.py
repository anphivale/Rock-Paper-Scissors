
products = {
    "яблоко": 50,
    "банан": 30,
    "молоко": 80,
    "хлеб": 40
}

cart = {
    "яблоко": 2,
    "молоко": 1
}

product_to_add = "банан"

if product_to_add in products:
    if product_to_add in cart:
        cart[product_to_add] + 1
    else:
        cart[product_to_add] - 1
else:
    print("Товара нет в каталоге")

print(cart)










#user = {
    #"username": "Linda",
    #"email": "",
    #"age": 35
#}

#for i in user:
    #if user[i] == "" or user[i] is None:
        #print(f"Ошибка в поле: {i}")

#users = [
    #{"name": "Bill", "age": 15},
    #{"name": "Mark", "age": 23},
    #{"name": "Silvia", "age": 36},
    #{"name": "Tom", "age": 17},
#]

#for key in users:
    #if key["age"] < 18:
        #print(f"Не дорос: {key}")


#users = [
    #{"name": "Bill", "active": "no"},
    #{"name": "Mark", "active": "yes"},
    #{"name": "Silvia", "active": "no"},
    #{"name": "Tom", "active": "yes"},
#]

#for key in users:
    #if key["active"] == "no":
        #print("Спят:", key["name"])

plant_growth = []
rostok = 2
for rost in range(6):
    plant_growth.append(rostok)
    rostok += 1
print(plant_growth)

count = sum(plant_growth)
print(count)
