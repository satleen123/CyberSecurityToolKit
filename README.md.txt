# Cyber Security Toolkit

## Project Overview

Cyber Security Toolkit is a Python-based networking project developed as part of a Cybersecurity Internship. The toolkit scans TCP ports on a target machine, identifies common services running on open ports, and generates a scan report. The project demonstrates socket programming, multithreading, and modular Python development.

---

## Features

- TCP Port Scanner
- Multi-threaded Scanning
- Common Service Detection
- Scan Report Generation
- Modular Project Structure
- User-defined Target IP
- User-defined Port Range

---

## Technologies Used

- Python 3
- Socket Programming
- Threading Module
- VS Code
- Kali Linux
- Windows 10
- VMware Workstation

---

## Project Structure

CyberSecurityToolKit/
│
├── modules/
│   ├── port_functions.py
│   ├── service_names.py
│   └── thread_scanner.py
│
├── reports/
│   └── scan_report.txt
│
├── main.py
├── README.md
└── requirements.txt

---

## How to Run

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/CyberSecurityToolKit.git

2. Install Python 3

3. Run

python main.py

4. Enter

- Target IP
- Start Port
- End Port

The toolkit scans the target and generates a report.

---

## Sample Output

========================================
CYBER SECURITY TOOLKIT
========================================

Target IP : 192.168.x.x

Scanning...

[+] Port 22 is OPEN --> SSH

[+] Port 80 is OPEN --> HTTP

Scan Completed.

---

## Future Improvements

- Banner Grabbing
- Vulnerability Detection
- WHOIS Lookup
- DNS Lookup
- Web Security Scanner

---

## Author

Satleen Singh

MCA (Cyber Security)

Amity University