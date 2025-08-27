
def write_mode():
    with open("Audi.txt", "w") as f:
        f.write("This file was created in WRITE mode.\n")
    print("✅ File created/overwritten in WRITE mode.")

def append_mode():
    with open("Audi.txt", "a") as f:
        f.write("This line was added in APPEND mode.\n")
    print("✅ Line appended in APPEND mode.")

def read_mode():
    try:
        with open("Audi.txt", "r") as f:
            content = f.read()
        print("📖 File Content in READ mode:\n", content)
    except FileNotFoundError:
        print("⚠️ File does not exist. Please use WRITE mode first to create it.")

def read_write_mode():
    try:
        with open("Audi.txt", "r+") as f:
            old_content = f.read()
            print("📖 Old Content:\n", old_content)
            f.seek(0)
            f.write("Updated Info\n")
        print("✅ File updated in READ+WRITE mode.")
    except FileNotFoundError:
        print("⚠️ File does not exist. Please use WRITE mode first to create it.")


def write_read_mode():
    with open("Audi 1.txt", "w+") as f:
        f.write("This file was opened in WRITE+READ mode.\n")
        f.seek(0)
        content = f.read()
    print("📖 New Content in WRITE+READ mode:\n", content)


def append_read_mode():
    with open("Audi 2.txt", "a+") as f:
        f.write("Extra line added in APPEND+READ mode.\n")
        f.seek(0)
        content = f.read()
    print("📖 File Content in APPEND+READ mode:\n", content)


# -------- Main Menu --------
while True:
    print("\n===== FILE ACCESS MODES MENU =====")
    print("1. Write Mode (w)")
    print("2. Append Mode (a)")
    print("3. Read Mode (r)")
    print("4. Read & Write Mode (r+)")
    print("5. Write & Read Mode (w+)")
    print("6. Append & Read Mode (a+)")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        write_mode()
    elif choice == "2":
        append_mode()
    elif choice == "3":
        read_mode()
    elif choice == "4":
        read_write_mode()
    elif choice == "5":
        write_read_mode()
    elif choice == "6":
        append_read_mode()
    elif choice == "7":
        print("👋 Exiting program. Goodbye!")
        break
    else:
        print("⚠️ Invalid choice. Please enter a number between 1 and 7.")