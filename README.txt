LOG FILE ANALYZER & ERROR MONITORING SYSTEM
===========================================

Requirements:
- Python 3.8 or later
- No external packages required

Files:
- main.py          : Console menu and user interaction
- log_analyzer.py  : Reading, validation, searching, analysis, reports
- sample.log       : Sample input data
- report.txt       : Created when you choose Generate detailed report

Log format:
YYYY-MM-DD HH:MM:SS LEVEL MODULE Message

Example:
2026-11-27 09:10:15 ERROR Payment Payment gateway failed

Supported levels: INFO, WARNING, ERROR

How to run:
1. Extract the ZIP folder.
2. Open the extracted folder in VS Code.
3. Open the terminal in that folder.
4. Run: python main.py
5. Select options from the menu.

Search options:
date, level, keyword, message, module, time
Search is case-insensitive and supports partial matches.

Notes:
- Blank lines are ignored.
- Invalid lines are reported separately and do not crash the application.
- Invalid calendar dates and times are also rejected.
- Analysis uses only successfully processed records.
- Choose menu option 7 to create report.txt.
