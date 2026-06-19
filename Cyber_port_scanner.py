import socket
import sys
from datetime import datetime


target_host = "scanme.nmap.org" 

try:
   
    target_ip = socket.gethostbyname(target_host)
except socket.gaierror:
    print("\n[!] Website ka naam samajh nahi aaya. Internet check karein.")
    sys.exit()

print("-" * 50)
print(f"Scanning Target: {target_host} ({target_ip})")
print(f"Time Started: {str(datetime.now())}")
print("-" * 50)

ports_to_scan = [21, 22, 80, 443]

for port in ports_to_scan:
    
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    s.settimeout(1.0)
   
    result = s.connect_ex((target_ip, port))
    

    if result == 0:
        print(f"Port {port}: OPEN   (Running)")
    else:
        print(f"Port {port}: CLOSED  (Protected)")
        
   
    s.close()

print("-" * 50)
print("Scanning is completed!")