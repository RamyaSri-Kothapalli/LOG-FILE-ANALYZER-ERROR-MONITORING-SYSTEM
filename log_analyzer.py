import re
from collections import Counter, defaultdict
from datetime import datetime


class LogAnalyzer:
    """Read, validate, search, analyze, and report structured log entries."""

    LOG_PATTERN = re.compile(
        r"^(?P<date>\d{4}-\d{2}-\d{2})\s+"
        r"(?P<time>\d{2}:\d{2}:\d{2})\s+"
        r"(?P<level>INFO|WARNING|ERROR)\s+"
        r"(?P<module>[A-Za-z0-9_.-]+)\s+"
        r"(?P<message>.+)$",
        re.IGNORECASE,
    )

    def __init__(self, filename):
        self.filename = filename
        self.logs = []
        self.invalid_logs = []

    def read_logs(self):
        """Load valid records; keep malformed lines separately."""
        self.logs.clear()
        self.invalid_logs.clear()

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                for line_number, raw_line in enumerate(file, start=1):
                    line = raw_line.strip()
                    if not line:
                        continue

                    match = self.LOG_PATTERN.fullmatch(line)
                    if not match:
                        self.invalid_logs.append((line_number, line, "Format does not match"))
                        continue

                    data = match.groupdict()
                    try:
                        datetime.strptime(data["date"], "%Y-%m-%d")
                        datetime.strptime(data["time"], "%H:%M:%S")
                    except ValueError:
                        self.invalid_logs.append((line_number, line, "Invalid date or time"))
                        continue

                    data["level"] = data["level"].upper()
                    self.logs.append(data)

            if not self.logs and not self.invalid_logs:
                print("The log file is empty.")
            else:
                print(
                    f"Loaded {len(self.logs)} valid entries and "
                    f"{len(self.invalid_logs)} invalid entries."
                )
            return True

        except FileNotFoundError:
            print(f"Error: '{self.filename}' was not found.")
        except OSError as exc:
            print(f"Unable to read the file: {exc}")
        return False

    def counts_by_level(self):
        counts = Counter(log["level"] for log in self.logs)
        return {level: counts.get(level, 0) for level in ("INFO", "WARNING", "ERROR")}

    def show_summary(self):
        counts = self.counts_by_level()
        print("\n---------- LOG SUMMARY ----------")
        print(f"Total valid entries : {len(self.logs)}")
        print(f"INFO                : {counts['INFO']}")
        print(f"WARNING             : {counts['WARNING']}")
        print(f"ERROR               : {counts['ERROR']}")
        print(f"Invalid entries     : {len(self.invalid_logs)}")

    def common_errors(self):
        messages = [
            log["message"] for log in self.logs if log["level"] == "ERROR"
        ]
        return Counter(messages).most_common()

    def show_common_errors(self):
        print("\n---------- MOST FREQUENT ERRORS ----------")
        errors = self.common_errors()
        if not errors:
            print("No errors found.")
            return
        for message, count in errors:
            print(f"{message} : {count}")

    def errors_by_date(self):
        counts = defaultdict(int)
        for log in self.logs:
            if log["level"] == "ERROR":
                counts[log["date"]] += 1
        return dict(sorted(counts.items()))

    def show_errors_by_date(self):
        print("\n---------- ERRORS BY DATE ----------")
        result = self.errors_by_date()
        if not result:
            print("No errors found.")
            return
        for date, count in result.items():
            print(f"{date} : {count}")

    def errors_by_module(self):
        counts = defaultdict(int)
        for log in self.logs:
            if log["level"] == "ERROR":
                counts[log["module"]] += 1
        return dict(sorted(counts.items()))

    def show_errors_by_module(self):
        print("\n---------- ERRORS BY MODULE ----------")
        result = self.errors_by_module()
        if not result:
            print("No errors found.")
            return
        for module, count in result.items():
            print(f"{module} : {count}")

    def search(self, field, value):
        """Case-insensitive partial search; keyword checks all text fields."""
        value = value.casefold()
        if field == "keyword":
            return [
                log for log in self.logs
                if any(value in str(item).casefold() for item in log.values())
            ]
        if field not in {"date", "time", "level", "module", "message"}:
            return []
        return [
            log for log in self.logs
            if value in log[field].casefold()
        ]

    def show_invalid_logs(self):
        print("\n---------- INVALID LOG ENTRIES ----------")
        if not self.invalid_logs:
            print("No invalid entries found.")
            return
        for line_number, line, reason in self.invalid_logs:
            print(f"Line {line_number}: {line} ({reason})")

    def generate_report(self, output_file="report.txt"):
        counts = self.counts_by_level()
        with open(output_file, "w", encoding="utf-8") as report:
            report.write("LOG FILE ANALYSIS REPORT\n")
            report.write("=" * 32 + "\n")
            report.write(f"Total valid entries: {len(self.logs)}\n")
            report.write(f"INFO: {counts['INFO']}\n")
            report.write(f"WARNING: {counts['WARNING']}\n")
            report.write(f"ERROR: {counts['ERROR']}\n")
            report.write(f"Invalid entries: {len(self.invalid_logs)}\n\n")

            report.write("MOST FREQUENT ERRORS\n")
            report.write("-" * 22 + "\n")
            errors = self.common_errors()
            if errors:
                for message, count in errors:
                    report.write(f"{message}: {count}\n")
            else:
                report.write("No errors found.\n")

            report.write("\nERRORS BY DATE\n")
            report.write("-" * 14 + "\n")
            for date, count in self.errors_by_date().items():
                report.write(f"{date}: {count}\n")

            report.write("\nERRORS BY MODULE\n")
            report.write("-" * 16 + "\n")
            for module, count in self.errors_by_module().items():
                report.write(f"{module}: {count}\n")

            report.write("\nINVALID ENTRIES\n")
            report.write("-" * 16 + "\n")
            if self.invalid_logs:
                for line_number, line, reason in self.invalid_logs:
                    report.write(f"Line {line_number}: {line} ({reason})\n")
            else:
                report.write("No invalid entries.\n")

        return output_file
