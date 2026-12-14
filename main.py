from log_analyzer import LogAnalyzer


def main():
    analyzer = LogAnalyzer("sample.log")
    if not analyzer.read_logs():
        return

    while True:
        print("\n========== LOG FILE ANALYZER ==========")
        print("1. Log summary")
        print("2. Most common errors")
        print("3. Errors by date")
        print("4. Errors by module")
        print("5. Search logs")
        print("6. Show invalid entries")
        print("7. Generate detailed report")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            analyzer.show_summary()
        elif choice == "2":
            analyzer.show_common_errors()
        elif choice == "3":
            analyzer.show_errors_by_date()
        elif choice == "4":
            analyzer.show_errors_by_module()
        elif choice == "5":
            search_menu(analyzer)
        elif choice == "6":
            analyzer.show_invalid_logs()
        elif choice == "7":
            try:
                path = analyzer.generate_report()
                print(f"Report generated: {path}")
            except OSError as exc:
                print(f"Could not write report: {exc}")
        elif choice == "8":
            print("Thank you for using Log File Analyzer.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


def search_menu(analyzer):
    print("\nSearch fields: date, level, keyword, message, module, time")
    field = input("Enter field: ").strip().lower()
    allowed = {"date", "level", "keyword", "message", "module", "time"}
    if field not in allowed:
        print("Invalid search field.")
        return
    value = input("Enter search text: ").strip()
    if not value:
        print("Search text cannot be empty.")
        return
    results = analyzer.search(field, value)
    if not results:
        print("No matching log entries found.")
        return
    print(f"\nFound {len(results)} matching entr(y/ies):")
    for item in results:
        print(item)


if __name__ == "__main__":
    main()
