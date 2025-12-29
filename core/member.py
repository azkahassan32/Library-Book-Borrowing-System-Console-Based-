from utils.file_manager import Basebookhandler

class Members:

    def save_member(self, username, bookname):
        with Basebookhandler("data/members.txt") as file:
            file.write(f"\nMember: {username} | Book Borrowed: {bookname}")

    def member_detail(self, username):
        found = False
        with Basebookhandler("data/members.txt", "r") as file:
            for line in file:
                if username.lower() in line.lower():
                    print(line.strip())
                    found = True

        if not found:
            print("No record found for this member.")