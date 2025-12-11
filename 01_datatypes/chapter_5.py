#Set
essential_spices = {"cardmom","ginger","cinnamon"}
optional_spices = {"black pepper","ginger","cloves"}

all_spices = essential_spices | optional_spices
print(f"All spices are {all_spices}")

common_spices = essential_spices & optional_spices
print(f"common spices are {all_spices}")

only_in_essential = essential_spices - optional_spices
print(f"Only Essiential spices {only_in_essential}")