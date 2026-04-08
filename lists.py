import random 

""" Shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "eggs", "cheese"] """

""" print(Shopping_list[1])

Shopping_list[1] = "bananas" """

#len() 
"""print(f"We have {len(Shopping_list)} items on the list.") """

#append()
#Shopping_list.append(["flour", "sugar", "baking powder"])

#extend()
""" Shopping_list.extend(["flour", "sugar", "baking powder"]) """

#remove()
""" Shopping_list.remove("cheese") """

""" for item in Shopping_list.copy():
    if item == "cheese":
        Shopping_list.remove(item) """

#count()
""" n = Shopping_list.count("cheese") """

""" print(f"There are {n} cheese items on the list.") """

#index()
""" apple_index = Shopping_list.index("apples")
Shopping_list[apple_index] = "bananas" """
""" Shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "eggs", "cheese"] """

#item in
""" found = "milk" in Shopping_list """ 

""" for item in Shopping_list:
    if item == "soy milk":
        found = True
        break """


""" if found:
    print("Milk is already on the list.")
else:
    print("There is no milk on the list.") """

#sort()




""" print(Shopping_list)

Shopping_list.sort(reverse=True)

print(Shopping_list) """

#reverse()

""" print(Shopping_list)

Shopping_list.reverse()

print(Shopping_list) """

#random
Shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "eggs", "cheese"]

random_item = random.choice(Shopping_list)

print(random_item)

""" for item in Shopping_list:
    print(item) """