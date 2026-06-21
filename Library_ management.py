books = []

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        books.append({
            "id": book_id,
            "title": title,
            "author": author
        })

        print("Book Added Successfully!")

    elif choice == "2":
        if len(books) == 0:
            print("No Books Found!")
        else:
            print("\n===== Book Records =====")
            for book in books:
                print("Book ID:", book["id"])
                print("Title:", book["title"])
                print("Author:", book["author"])
                print("-" * 20)

    elif choice == "3":
        search_title = input("Enter Book Title: ")

        found = False

        for book in books:
            if book["title"].lower() == search_title.lower():
                print("\nBook Found!")
                print("Book ID:", book["id"])
                print("Title:", book["title"])
                print("Author:", book["author"])
                found = True

        if not found:
            print("Book Not Found!")

    elif choice == "4":
        delete_title = input("Enter Book Title to Delete: ")

        found = False

        for book in books:
            if book["title"].lower() == delete_title.lower():
                books.remove(book)
                print("Book Deleted Successfully!")
                found = True
                break

        if not found:
            print("Book Not Found!")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
