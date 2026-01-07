import socket
import concurrent.futures
from datetime import datetime

def scan_port(ip, port):
    """Prüft einen einzelnen Port auf der Ziel-IP."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1.0) # Etwas höheres Timeout für stabilere WLAN-Scans
            if s.connect_ex((ip, port)) == 0:
                print(f"  [+] Port {port:5} ist OFFEN")
                return port
    except:
        pass
    return None

def main():
    target = input("Bitte die Ziel-IP der Kamera eingeben: ")
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("Fehler: Host nicht gefunden.")
        return

    print(f"\nStarte High-Speed Scan auf: {target_ip}")
    print(f"Zeitpunkt: {datetime.now().strftime('%H:%M:%S')}")
    print("-" * 50)

    open_ports = []
    # Wir scannen alle Ports von 1 bis 65535
    all_ports = range(1, 65536)

    # Max_workers bestimmt die Geschwindigkeit. 
    # 500-1000 ist ein guter Wert für moderne PCs/Netzwerke.
    with concurrent.futures.ThreadPoolExecutor(max_workers=500) as executor:
        # Erstelle eine Liste von Aufgaben
        futures = [executor.submit(scan_port, target_ip, port) for port in all_ports]
        
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            if result:
                open_ports.append(result)

    print("-" * 50)
    print(f"Scan abgeschlossen um: {datetime.now().strftime('%H:%M:%S')}")
    if open_ports:
        open_ports.sort()
        print(f"Gefundene offene Ports: {open_ports}")
    else:
        print("Keine offenen Ports gefunden.")
    print("-" * 50)

if __name__ == "__main__":
    main()