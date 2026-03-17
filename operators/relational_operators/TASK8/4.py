age = int(input("Enter your age: "))

if age >= 18:
    seats = input("Are seats available? ")
    if seats == "yes":
        print("Ticket booked")
    else:
        print("House full")
else:
    print("Not eligible to watch the movie")
