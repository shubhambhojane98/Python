staff = [ ("Amit",17) , ("Shubham",16),("Ritesh",14)]


for name , age in staff:
    if age <= 18:
        print(f"{name} elgible to manage staff")
        break
else:
    print(f"No one eligible to mange staff")