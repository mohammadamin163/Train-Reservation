trains = ["Tehran to Mashhad", "Tehran to Shiraz", "Tabriz to Tehran"]
reservations = []

while True:
    print("\n--- Train Reservation System ---")
    print("1. Show Trains")
    print("2. Reserve Ticket")
    print("3. Show Reservations")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("\nAvailable Trains:")
        for train in trains:
            print(train)

    elif choice == "2":
        name = input("Enter your name: ")
        train = input("Enter train name: ")

        if train in trains:
            reservations.append(name + " - " + train)
            print("Ticket reserved successfully!")
        else:
            print("Train not found!")

    elif choice == "3":
        print("\nReservations:")
        for reservation in reservations:
            print(reservation)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
