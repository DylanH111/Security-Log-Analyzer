Security Log Analyzer
---------------------

Project Overview
----------------
This is a beginner level Security Log Analyzer made with Python. 
It detects repeated failed login attempts from the individual IP addresses, this could be a sign of a brute-force attack or other malicious activity.

The Problem
-----------
Several Organizations receive login  activity from different users on different devices/IPs. Repeated failed login attempts can be a warning that something malicious is happening.

What This Program Does
----------------------
This program reads login data from a sample file, it also does the following:
- Identifies failed login attempts.
- Counts failed attempts for each IP address.
- Displays failed attempts for each IP address.
- Flags IP addresses with 5 or mroe failed attempts.

Technologies Used
-----------------
The following technologies were used:
- Python
- VS Code
- Github and Git

The project uses basic Python, including file handling, dictionaries, loops, conditional statements and strings.

Nothing additional is required.

How to Run
----------
1. Download/Clone the repository.
2. Check to ensure main.py and login_logs.txt are in the same folder.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:
'python main.py'

The program will display a summary of failed login attempts identify any IP addresses that reach the detection threshold.


