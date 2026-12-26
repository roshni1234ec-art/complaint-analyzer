from analyzer import find_category

while True:
    complaint = input("\nType a complaint (or 'exit' to stop): ")
    if complaint.lower() == "exit":
        break
    print("Category:", find_category(complaint))
    