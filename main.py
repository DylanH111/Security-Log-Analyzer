# Security Log Analyzer
# Name: Dylan Hill

# Goal: The goal of this project is to analyze login activity to identify suspicious login attempts.

# Failed login attempts
failed_logins = {}

# Open logs
with open("login_logs.txt", "r") as file:
    for line in file:
        if "FAILED" in line:
            parts = line.split(" - ")
            ip_address = parts[1]

            if ip_address in failed_logins:
                failed_logins[ip_address] += 1
            else:
                failed_logins[ip_address] = 1

# Display failed login attempts
print("FAILED LOGIN SUMMARY")
print("--------------------")

for ip_address, count in failed_logins.items():
    print(ip_address, "-", count, "failed attempts")

# Detect suspicious logs
print("\nSUSPICIOUS LOGS")
print("---------------")

suspicious_count = 0

for ip_address, count in failed_logins.items():
    if count >= 5:
        print("WARNING:", ip_address, "has", count, "failed attempts.")
        suspicious_count += 1

if suspicious_count == 0:
    print("No suspicious activity detected.")

# Create security report based on logs
total_failed = sum(failed_logins.values())

print("\nSECURITY REPORT")
print("--------------------")
print("Total failed login attempts:", total_failed)
print("Unique IP addresses:", len(failed_logins))
print("Suspicious IP addresses:", suspicious_count)

print("\nFinished Report.")