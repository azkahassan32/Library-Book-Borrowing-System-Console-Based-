import sys
from core.book import Books,PremiumBooks
from core.member import Members

def exit_program():
    print("Good Bye!")
    sys.exit()

print("Welcome to our Library Book Borrowing System")

while True:
    try:
        choice = int(input(
            "\nChoose option:\n"
            "1 - Add Base Book\n"
            "2 - Add Premium Book\n"
            "3 - Check Member Details\n"
            "4 - Exit\n"
        ))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if choice == 1:
        username = input("Enter your name: ")
        bookname = input("Enter book name: ")
        amount = input("Enter amount: ")
        duration = input("Enter duration: ")

        book = Books()
        member = Members()

        book.save_book(username, bookname, amount, duration, "Base")
        member.save_member(username, bookname)

    elif choice == 2:
        username = input("Enter your name: ")
        bookname = input("Enter book name: ")
        amount = input("Enter amount: ")
        duration = input("Enter duration: ")

        book = PremiumBooks()
        member = Members()

        book.save_premium_book(username, bookname, amount, duration)
        member.save_member(username, bookname)

    elif choice == 3:
        name = input("Enter member name to search: ")
        member = Members()
        member.member_detail(name)

    elif choice == 4:
        exit_program()

    else:
        print("Invalid option.")
