seat_type = input("Enter seat type: ").lower()

match seat_type:
    case "sleeper":
        print("Slepper Class- NON Ac")
    case "ac":
        print("AC Class- Comfort Seats")
    case "luxury":
        print("Premium Ac Seats")