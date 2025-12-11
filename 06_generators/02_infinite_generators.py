def infinite_chai():
    count =1
    while True:
        yield f"Refill #{count}"
        count +=1

refill = infinite_chai()
user2 = infinite_chai()

for __ in range(5):
    print(next(refill))

for __ in range(5):
    print(next(user2))