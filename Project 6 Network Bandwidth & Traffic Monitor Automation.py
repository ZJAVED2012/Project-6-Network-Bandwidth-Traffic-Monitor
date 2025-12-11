import psutil
import csv
import json
import time
import random
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

# -----------------------
# Network Interfaces
# -----------------------
interfaces = ["Ethernet0", "Wi-Fi", "VPN"]

# -----------------------
# Threshold for Alerts (Mbps)
# -----------------------
BANDWIDTH_THRESHOLD = 80

# -----------------------
# Simulation Mode: Bandwidth Usage
# -----------------------
def simulate_bandwidth(interface):
    # Random bandwidth in Mbps
    usage = random.randint(1, 100)
    return {"interface": interface, "bandwidth_mbps": usage, "time": str(datetime.now())}

# -----------------------
# Save CSV
# -----------------------
def save_csv(data):
    filename = "bandwidth_report.csv"
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Interface", "Bandwidth(Mbps)", "Timestamp"])
        for entry in data:
            writer.writerow([entry["interface"], entry["bandwidth_mbps"], entry["time"]])
    print(f"✔ CSV Saved: {filename}")

# -----------------------
# Save JSON
# -----------------------
def save_json(data):
    filename = "bandwidth_report.json"
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)
    print(f"✔ JSON Saved: {filename}")

# -----------------------
# Send Email Alert
# -----------------------
def send_email(high_interfaces):
    sender = "zeeshan.javed@iub.edu.pk"
    receiver = "zeeshanjaved6767@gmail.com"
    password = "vsdjixcrmiihecvk"  # Gmail App Password

    subject = "Network Alert: High Bandwidth Usage"
    body = f"The following interfaces exceeded {BANDWIDTH_THRESHOLD} Mbps:\n{', '.join(high_interfaces)}"

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = receiver

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
        server.quit()
        print(f"📧 Email Alert Sent to {receiver}:\n{body}\n")
    except Exception as e:
        print("❌ Email sending failed:", e)

# -----------------------
# MAIN SCRIPT
# -----------------------
print("\nStarting Network Bandwidth & Traffic Monitor...\n")
time.sleep(1)

results = []
high_interfaces = []

for interface in interfaces:
    usage = simulate_bandwidth(interface)
    results.append(usage)
    print(f"Interface {interface}: {usage['bandwidth_mbps']} Mbps")
    if usage['bandwidth_mbps'] > BANDWIDTH_THRESHOLD:
        high_interfaces.append(interface)
    time.sleep(0.5)

# Save Reports
save_csv(results)
save_json(results)

# Send Alerts if Threshold Exceeded
if high_interfaces:
    send_email(high_interfaces)
    print("⚠ High Bandwidth Detected on:", high_interfaces)
else:
    print("✔ All Interfaces are within safe limits.")

print("\nProject 6 Completed Successfully! 🚀")
