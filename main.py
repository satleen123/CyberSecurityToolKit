from modules.thread_scanner import scan_single_port
import threading 

print("=" * 40)
print("        CYBER SECURITY TOOLKIT ")
print("=" * 40)

target = input("Enter taret ip: ")

start_port = int(input("Enter start Port: "))
end_port = int(input("Enter End Port: "))

print("\n Scanning...\n")

report = open("reports/scan_report.txt", "w")

report.write("Cyber Security Toolkit Scan report\n")
report.write("=" * 40 + "\n")
report.write(f"Target IP : {target}\n")
report.write(f"Port Range : {start_port}-{end_port}\n\n")

threads = []

for port in range(start_port, end_port + 1):

    thread = threading.Thread(
        target=scan_single_port,
        args=(target, port, report)
    )

    threads.append(thread)

    thread.start()

for thread in threads:
    thread.join()

report.close()

print("\nScan Completed.")
print("Report saved in reports/scan_report.txt")