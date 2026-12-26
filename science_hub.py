"""Science Hub: main menu."""


def coming_soon():
    print("This part is not added yet.")


# Replace coming_soon with each teammate's function as their code is merged.
CATEGORIES = {
    "1": ("Unit converter", coming_soon),
    "2": ("Periodic table", coming_soon),
    "3": ("Science calculators", coming_soon),
    "4": ("History", coming_soon),
}


def show_menu():
    print("\n=== SCIENCE HUB ===")
    for number, (name, _) in CATEGORIES.items():
        print(f"{number}. {name}")
    print("0. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter a number (0-4): ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        if choice in CATEGORIES:
            name, run = CATEGORIES[choice]
            print(f"\n--- {name} ---")
            run()
        else:
            print("Invalid choice. Please enter a number from 0 to 4.")


if __name__ == "__main__":
    main()
