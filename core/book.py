from utils.file_manager import Basebookhandler

class Books:
    def save_book(self, username, bookname, amount, duration, book_type):
        with Basebookhandler("data/records.txt", "a") as file:
            file.write(
                f"\nUsername: {username} | Book: {bookname} | "
                f"Amount: {amount} | Duration: {duration} | Type: {book_type}"
            )
        print(f"{book_type} book saved successfully!")


class PremiumBooks(Books):
    def save_premium_book(self, username, bookname, amount, duration):
        super().save_book(username, bookname, amount, duration, "Premium")
