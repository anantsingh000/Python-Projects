from datetime import datetime

# Dictionary to store books
library = {
    "B1": {"title": "Mathematics Part 1 (Class 12)", "available": True},
    "B2": {"title": "Mathematics Part 2 (Class 12)", "available": True},
    "B3": {"title": "Physics Part 1 (Class 12)", "available": True},
    "B4": {"title": "Physics Part 2 (Class 12)", "available": True},
    "B5": {"title": "Chemistry Part 1 (Class 12)", "available": True},
    "B6": {"title": "Chemistry Part 2 (Class 12)", "available": True},
    "B7": {"title": "Biology (Class 12)", "available": True},
    "B8": {"title": "English Core (Class 12)", "available": True},
    "B9": {"title": "English Supplementary Reader (Class 12)", "available": True},
    "B10": {"title": "Computer Science with Python (Class 12)", "available": True},
    "B11": {"title": "Physical Education (Class 12)", "available": True},
    "B12": {"title": "Economics - Microeconomics (Class 12)", "available": True},
    "B13": {"title": "Economics - Macroeconomics (Class 12)", "available": True},
    "B14": {"title": "Business Studies (Class 12)", "available": True},
    "B15": {"title": "Accountancy Part 1 (Class 12)", "available": True},
    "B16": {"title": "Accountancy Part 2 (Class 12)", "available": True},
    "B17": {"title": "Political Science Part 1 (Class 12)", "available": True},
    "B18": {"title": "Political Science Part 2 (Class 12)", "available": True},
    "B19": {"title": "History Part 1 (Class 12)", "available": True},
    "B20": {"title": "History Part 2 (Class 12)", "available": True}
}

# ----------- Issue Book -----------
def issue_book():
    print("\n📖 Available Books:")
    for book_id, info in library.items():
        if info["available"]:
            print(f"{book_id} → {info['title']}")

    book_id = input("\nEnter Book ID to issue: ").strip()

    if book_id not in library:
        print("❌ Invalid Book ID.")
        return

    if not library[book_id]["available"]:
        print("⚠️ Book already issued.")
        return

    student = input("Enter Student Name: ").strip()
    days = int(input("Enter number of days to issue: "))

    issue_date = datetime.now()

    library[book_id].update({
        "available": False,
        "student": student,
        "issue_date": issue_date,
        "days": days
    })

    print("\n✅ Book Issued Successfully!")
    print(f"📘 Book: {library[book_id]['title']}")
    print(f"👤 Student: {student}")
    print(f"📅 Return within: {days} days")

    print("\n⚠️ Fine Policy:")
    print("1st week: ₹10/day/book")
    print("2nd week: ₹20/day/book")
    print("3rd week: ₹60/day/book")
    print("...increasing progressively\n")


# ----------- Calculate Fine -----------
def calculate_fine(extra_days):
    fine = 0
    day = 1

    for i in range(extra_days):
        week = (i // 7) + 1
        
        rate = 10
        for w in range(1, week + 1):
            rate *= w
        
        fine += rate

    return fine


# ----------- Return Book -----------
def return_book():
    book_id = input("\nEnter Book ID to return: ").strip()

    if book_id not in library:
        print("❌ Invalid Book ID.")
        return

    if library[book_id]["available"]:
        print("⚠️ This book was not issued.")
        return

    issue_date = library[book_id]["issue_date"]
    allowed_days = library[book_id]["days"]

    return_date = datetime.now()
    total_days = (return_date - issue_date).days

    print(f"\n📘 Book: {library[book_id]['title']}")
    print(f"👤 Student: {library[book_id]['student']}")
    print(f"📅 Days used: {total_days} days")

    if total_days <= allowed_days:
        print("✅ Returned on time. No fine.")
    else:
        extra_days = total_days - allowed_days
        fine = calculate_fine(extra_days)
        print(f"⚠️ Late by {extra_days} days")
        print(f"💰 Fine to pay: ₹{fine}")

    # Reset book
    library[book_id] = {
        "title": library[book_id]["title"],
        "available": True
    }

    print("📚 Book returned successfully!")


# ----------- View Books -----------
def view_books():
    print("\n📚 Library Status:")
    for book_id, info in library.items():
        status = "Available" if info["available"] else f"Issued to {info['student']}"
        print(f"{book_id} → {info['title']} [{status}]")


# ----------- Main Menu -----------
def main():
    while True:
        print("\n========== 📚 LIBRARY MENU ==========")
        print("1. Issue Book")
        print("2. Return Book")
        print("3. View Books")
        print("4. Exit")
        print("====================================")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            issue_book()
        elif choice == "2":
            return_book()
        elif choice == "3":
            view_books()
        elif choice == "4":
            print("\n🙏 Thank you for using the Library System!")
            break
        else:
            print("❌ Invalid choice. Try again.")


# Run program
main()