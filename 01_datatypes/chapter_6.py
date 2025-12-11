#Dictionaries

chai_order = dict(type = "Masala Chai",size="Large", sugar=2)

print(f"Chai Order : {chai_order}")


chai_recipe = {}
chai_recipe["base"] = "black tea"
chai_recipe["liquid"] = "milk"
print(f"chai recipe  {chai_recipe['base']}")
print(f"chai recipe  {chai_recipe}")

del chai_recipe["liquid"]
print(f"chai recipe  {chai_recipe}")

chai_order = {"type": "Ginger Tea",  "size" : "Medium", "sugar" : 2}

# print(f"Order details(key): {chai_order.keys()}")
# print(f"Order details(value): {chai_order.values()}")
# print(f"Order details(items): {chai_order.items()}")

last_item = chai_order.popitem()
print(f"Last item : {last_item} ")

extra_spices = {"cardmom":"curshed", "ginger" :"sliced"}
chai_recipe.update(extra_spices)
print(f"chai receipe : {chai_recipe} ")

customer_note = chai_order.get("size","No Note")
print(f"customer_note is : {customer_note}")

