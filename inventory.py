import os
import platform
import socket
import psutil
import json
from datetime import datetime


def get_system_info():
    info = {
        "Computer Name": socket.gethostname(),
        "Username": os.getlogin(),
        "Operating System": platform.system() + " " + platform.release(),
        "Local IP": socket.gethostbyname(socket.gethostname()),
        "CPU Cores": psutil.cpu_count(logical=True),
        "CPU Usage (%)": psutil.cpu_percent(interval=1),
        "Total RAM (GB)": round(psutil.virtual_memory().total / (1024 ** 3), 2),
        "RAM Usage (%)": psutil.virtual_memory().percent,
        "Disk Total (GB)": round(psutil.disk_usage('/').total / (1024 ** 3), 2),
        "Disk Free (GB)": round(psutil.disk_usage('/').free / (1024 ** 3), 2),
        "Disk Usage (%)": psutil.disk_usage('/').percent
    }

    return info


def display_info(info):
    print("\n=== SYSTEM INVENTORY REPORT ===\n")
    for key, value in info.items():
        print(f"{key}: {value}")


def save_to_txt(info):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"report_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("=== SYSTEM INVENTORY REPORT ===\n\n")
        for key, value in info.items():
            file.write(f"{key}: {value}\n")

    print(f"\n[+] TXT report saved as {filename}")


def save_to_json(info):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"report_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(info, file, indent=4)

    print(f"[+] JSON report saved as {filename}")


def run_health_check():
    print("\n=== SYSTEM HEALTH CHECK ===\n")

    cpu_usage = psutil.cpu_percent(interval=1)
    ram_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage('/').percent

    issues_found = False

    if cpu_usage > 85:
        print(f"[WARNING] High CPU usage: {cpu_usage}%")
        issues_found = True
    else:
        print(f"[OK] CPU usage is normal: {cpu_usage}%")

    if ram_usage > 80:
        print(f"[WARNING] High RAM usage: {ram_usage}%")
        issues_found = True
    else:
        print(f"[OK] RAM usage is normal: {ram_usage}%")

    if disk_usage > 90:
        print(f"[WARNING] Disk usage is high: {disk_usage}%")
        issues_found = True
    else:
        print(f"[OK] Disk usage is normal: {disk_usage}%")

    if not issues_found:
        print("\nSystem health looks good.")


def main():
    while True:
        print("\n=== WINDOWS INVENTORY TOOL ===")
        print("1. Show system info")
        print("2. Save report to TXT and JSON")
        print("3. Run health check")
        print("4. Exit")

        choice = input("\nChoose an option (1-4): ")

        if choice == "1":
            system_info = get_system_info()
            display_info(system_info)

        elif choice == "2":
            system_info = get_system_info()
            save_to_txt(system_info)
            save_to_json(system_info)

        elif choice == "3":
            run_health_check()

        elif choice == "4":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()