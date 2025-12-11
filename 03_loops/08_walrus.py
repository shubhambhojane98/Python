
value = 13

if remainder := value % 5:
    print(f"Not divisble, remainder is {remainder}")

available_size = ["small", "medium","large"]

if(requested_size := input("Enter your chai cup size: ")) in available_size:
    print(f"Print request {requested_size} chai")
else:
    print(f"Size is unavailable - {requested_size}")
    
flavours = ["masala","ginger", "lemon","mint"]

print("Available flavour: " , flavours)
while(flavour := input("Choose your flavour : ")) not in flavours:
    print(f"Sorry {flavour} is not available")

print(f"You choose {flavour} chai")