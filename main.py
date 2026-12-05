from services.library_service import LibraryService


def show_menu():
    print("\n==============================================")
    print(" LIBRARY BORROWING AND FINE RECONCILIATION")
    print("==============================================")
    print("1. Add Member")
    print("2. Add Resource")
    print("3. View Members and Resources")
    print("4. Search Resource")
    print("5. Issue Resource")
    print("6. Return Resource")
    print("7. View Loans")
    print("8. Daily Reconciliation Report")
    print("9. Exit")


def main():
    library = LibraryService()
    while True:
        show_menu()
        choice = input("Enter choice: ").strip()
        try:
            if choice == "1":
                library.add_member(
                    input("Member ID: ").strip(),
                    input("Member Name: ").strip(),
                    input("Email: ").strip()
                )
                print("Member added successfully.")
            elif choice == "2":
                library.add_resource(
                    input("Resource ID: ").strip(),
                    input("Title: ").strip(),
                    input("Type (Book/Digital): ").strip()
                )
                print("Resource added successfully.")
            elif choice == "3":
                print("\nMEMBERS")
                for member in library.list_members():
                    print(member)
                print("\nRESOURCES")
                for resource in library.list_resources():
                    print(resource)
            elif choice == "4":
                print(library.search_resource(input("Resource ID: ").strip()))
            elif choice == "5":
                loan = library.issue_resource(
                    input("Loan ID: ").strip(),
                    input("Member ID: ").strip(),
                    input("Resource ID: ").strip(),
                    input("Issue Date (DD-MM-YYYY): ").strip()
                )
                print("Resource issued. " + str(loan))
            elif choice == "6":
                fine = library.return_resource(
                    input("Loan ID: ").strip(),
                    input("Return Date (DD-MM-YYYY): ").strip()
                )
                print(f"Resource returned. Fine recorded: Rs. {fine}")
            elif choice == "7":
                for loan in library.list_loans():
                    print(loan)
            elif choice == "8":
                report = library.reconciliation_report(
                    input("Report date (DD-MM-YYYY): ").strip()
                )
                print("\nDAILY RECONCILIATION")
                print("Issued:", len(report["issued"]))
                print("Returned:", len(report["returned"]))
                print("Overdue:", len(report["overdue"]))
                print("Outstanding fines: Rs.", report["outstanding_fines"])
            elif choice == "9":
                print("Thank you for using the Library System.")
                break
            else:
                print("Invalid choice. Select 1 to 9.")
        except (ValueError, OSError, KeyError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
