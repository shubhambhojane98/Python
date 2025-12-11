#Lists
ingredients = ["water" ,"milk ","black tea"]

ingredients.append("sugar")
print(f"Ingredients are : {ingredients}")

ingredients.remove("water")
print(f"Ingredients are : {ingredients}")


spice_option = ["cardmom","ginger"]
chai_ingredients = ["water","milk"]

chai_ingredients.extend(spice_option)
print(f"chai : {chai_ingredients}")

chai_ingredients.insert(2, "black tea")
print(f"chai : {chai_ingredients}")

last_added = chai_ingredients.pop()
print (f'Last added {last_added}')
print(f"chai : {chai_ingredients}")
chai_ingredients.reverse()
print(f"chai : {chai_ingredients}")
chai_ingredients.sort()
print(f"chai : {chai_ingredients}")


strong_brew = ["black_tea","water"] * 3
print(f"String brew {strong_brew}")






