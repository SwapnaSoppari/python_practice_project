# main.py

from basics.hello_world import hello_world_demo
from data_types.data_types import data_types_demo
from operators.operators import operators_demo

def main():
    while True:
        print("\nSelect exercise:")
        print("1. Basics")
        print("2. Data Types")
        print("3. Operators")
        print("4. Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            hello_world_demo()
        elif choice == "2":
            data_types_demo()
        elif choice == "3":
            operators_demo()
        elif choice == "4":
            break
        else:
            print("Invalid choice. Try again!")

if __name__ == "__main__":
    main()

