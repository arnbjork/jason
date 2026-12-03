
from models import Habit, DailyHabit, WeeklyHabit, HabitManager
manager = HabitManager()
manager.load()


while True:
    print("\n--- HABIT TRACKER ---")
    print("1. Lägg till daglig vana")
    print("2. Lägg till veckovana")
    print("3. Visa vanor")
    print("4. Checka in")
    print("5. Spara")
    print("6. Avsluta")

    choice = input("Välj: ")

    if choice == "1":
        name = input("Namn på vana: ")
        description = input("Beskrivning: ")

        habit = DailyHabit(name, description)
        manager.add_habit(habit)

        print("Daglig vana skapad!")

    elif choice == "2":
        name = input("Namn på vana: ")
        description = input("Beskrivning: ")
        goal = int(input("Mål per vecka: "))

        habit = WeeklyHabit(name, description, goal)
        manager.add_habit(habit)

        print("Veckovana skapad!")

    elif choice == "3":
        habits = manager.get_habits()

        if not habits:
            print("Det finns inga vanor ännu.")

        for i, habit in enumerate(habits):
            print(f"\n{i + 1}. {habit.get_name()}")
            print(habit.get_description())
            print(habit.get_status())

    elif choice == "4":
        habits = manager.get_habits()

        if not habits:
            print("Det finns inga vanor att checka in.")
            continue

        for i, habit in enumerate(habits):
            print(f"{i + 1}. {habit.get_name()}")

        try:
            index = int(input("Vilken vana vill du checka in? ")) - 1

            if 0 <= index < len(habits):
                print(habits[index].check_in())
            else:
                print("Ogiltigt val.")

        except ValueError:
            print("Skriv ett giltigt nummer.")

    elif choice == "5":
        manager.save()
        print("Vanor sparade!")

    elif choice == "6":
        manager.save()
        print("Programmet avslutas.")
        break

    else:
        print("Ogiltigt val.")