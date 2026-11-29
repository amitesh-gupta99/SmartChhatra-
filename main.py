# main.py
# The main menu that connects every team member's module.
# Run the whole app with:  python3 main.py

import study
# import finance      # friend 2 removes the # when finance.py is ready
# import gym          # friend 3 removes the # when gym.py is ready

try:
    study.show_alerts()        # runs once every time the app opens

    while True:
        print("\n===== STUDENT LIFE PLANNER =====")
        print("1. Study Planner")
        print("2. Finance Tracker (coming soon)")
        print("3. Gym Tracker (coming soon)")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            study.run_study()
        elif choice == "2":
            print("Finance module is not connected yet.")
            # finance.run_finance()
        elif choice == "3":
            print("Gym module is not connected yet.")
            # gym.run_gym()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 4.")
except KeyboardInterrupt:      # Ctrl + C closes the app politely
    print("\nGoodbye!")
