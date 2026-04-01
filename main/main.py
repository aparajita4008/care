import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from module.seizure import handle_seizure
from module.heart import handle_heart_attack
from module.bp import handle_bp
from module.diabeties import handle_diabetes
from utils.report import get_report

MENU = {
    1: "Seizure",
    2: "Heart Attack",
    3: "Low BP",
    4: "Diabetes",
    5: "Print Report",
    6: "Exit",
}

def show_menu() -> int:
    print("\n╔══════════════════════════════╗")
    print("║     SELECT HEALTH ISSUE      ║")
    print("╠══════════════════════════════╣")
    for num, label in MENU.items():
        if num in (5, 6):
            print("╠══════════════════════════════╣")
        print(f"║  {num}. {label:<26}║")
    print("╚══════════════════════════════╝")

    while True:
        try:
            choice = int(input("Enter choice (1-6): "))
            if choice in MENU:
                return choice
            print("Please enter a number between 1 and 6.")
        except ValueError:
            print("Invalid input — please enter a number.")


def dispatch(choice: int, age: int) -> None:
    print(f"\n{'═'*40}")
    print(f"  Checking: {MENU[choice]}")
    print(f"{'═'*40}")
    if choice == 1:
        handle_seizure(age)
    elif choice == 2:
        handle_heart_attack()
    elif choice == 3:
        handle_bp()
    elif choice == 4:
        handle_diabetes()


def print_report(name, age, gender):
    from utils.report import get_report
    entries = get_report()
    print(f"\n--- Report for {name} ({age}, {gender}) ---")
    if not entries:
        print("  No checks recorded yet.")
    else:
        for e in entries:
            print(f"  [{e['time']}] {e['issue']}: {', '.join(e['findings'])}")


def main() -> None:
    print("\n╔══════════════════════════════╗")
    print("║    CAREPLUS SYSTEM           ║")
    print("╚══════════════════════════════╝")

    try:
        name   = input("\nEnter your name:   ").strip()
        age    = int(input("Enter your age:    "))
        gender = input("Enter your gender: ").strip()
    except ValueError:
        print("Invalid input — age must be a number.")
        sys.exit(1)

    print("\n--- Patient Details ---")
    print(f"  Name:   {name}")
    print(f"  Age:    {age}")
    print(f"  Gender: {gender}")

    while True:
        choice = show_menu()

        if choice == 6:
            print(f"\n{'═'*40}")
            print("  Exiting Health Monitor. Stay healthy!")
            print(f"{'═'*40}\n")
            break
        elif choice == 5:
            print_report(name, age, gender)
        else:
            dispatch(choice,age)
            print("\n✅ Check complete. Returning to menu...")


if __name__ == "__main__":
    main()