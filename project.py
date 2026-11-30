import socket
import sys


def show_computer_name():
    """דרישה 2: הצגת שם המחשב המקומי"""
    try:
        hostname = socket.gethostname()
        print(f"\n[+] Computer Name: {hostname}")
    except Exception as e:
        print(f"[-] Error getting computer name: {e}")


def show_local_ip():
    """דרישה 3: הצגת כתובת ה-IP המקומית של המחשב"""
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        print(f"\n[+] Computer Name: {hostname}")
        print(f"[+] Local IP Address: {local_ip}")
    except Exception as e:
        print(f"[-] Error getting local IP: {e}")


def convert_domain_to_ip():
    """דרישה 4: המרת שם דומיין לכתובת IP באמצעות DNS"""
    domain = input("\nEnter Domain: ").strip()
    try:
        ip = socket.gethostbyname(domain)
        print(f"IP Address: {ip}")
    except socket.gaierror:
        print("[-] Error: Could not resolve domain name (Invalid domain or no internet connection).")
    except Exception as e:
        print(f"[-] Error: {e}")


def check_tcp_port():
    """דרישה 5 & 7: בדיקת פורט TCP בודד מול IP או דומיין"""
    target = input("\nEnter IP or Domain: ").strip()
    try:
        port_input = input("Enter Port: ").strip()
        port = int(port_input)

        if not (1 <= port <= 65535):
            print("[-] Error: Port number must be between 1 and 65535.")
            return

        # יצירת Socket מסוג TCP
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2.0)  # דרישה 7: הגדרת זמן המתנה של 2 שניות

        # ניסיון התחברות
        result = sock.connect_ex((target, port))

        if result == 0:
            print(f"Port {port}: OPEN")
        else:
            print(f"Port {port}: CLOSED / NOT REACHABLE")

        sock.close()
    except ValueError:
        print("[-] Error: Invalid port number. Please enter an integer.")
    except Exception as e:
        print(f"[-] Error: {e}")


def scan_ports():
    """דרישה 6 & 7: סריקת פורטים 1 עד 100"""
    target = input("\nEnter IP or Domain: ").strip()
    print(f"...Scanning Ports 1-100 on {target}")

    open_ports_count = 0

    for port in range(1, 101):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.3)  # דרישה 7: זמן המתנה קצר (0.3 שניות) לסריקה מהירה

            result = sock.connect_ex((target, port))
            if result == 0:
                print(f"Port {port}: OPEN")
                open_ports_count += 1
            sock.close()
        except Exception:
            pass  # במקרה של שגיאה בפורט ספציפי ממשיכים לפורט הבא

    if open_ports_count == 0:
        print("[-] No open ports found in range 1-100.")

    print("!Scan Completed")


def main():
    """דרישה 1 & 8: לולאת תפריט ראשי והמשך עבודה עד ליציאה"""
    while True:
        print("\n========== NETWORK CHECKER ==========")
        print("1. Show My Computer Name")
        print("2. Show My Local IP")
        print("3. Convert Domain to IP")
        print("4. Check TCP Port")
        print("5. Scan Ports 1 - 100")
        print("6. Exit")

        choice = input("Enter Your Choice: ").strip()

        if choice == '1':
            show_computer_name()
        elif choice == '2':
            show_local_ip()
        elif choice == '3':
            convert_domain_to_ip()
        elif choice == '4':
            check_tcp_port()
        elif choice == '5':
            scan_ports()
        elif choice == '6':
            print("\nExiting program. Goodbye!")
            sys.exit()
        else:
            print("[-] Invalid choice. Please select an option between 1 and 6.")


if __name__ == "__main__":
    main()