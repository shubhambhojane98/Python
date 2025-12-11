names = ["Shubham","Vilas","Didi","Sudhir"]
bill = ["200","393","980","345"]

for name , amount in zip(names, bill):
    print(f"{name} paid {amount} rupee")