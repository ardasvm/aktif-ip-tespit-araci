import socket
import os
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect(("8.8.8.8", 80))
yerel_ip = s.getsockname()[0]
s.close()
ag = yerel_ip.rsplit(".", 1)[0]
print("AKTIF IP TESPIT ARACI")
print("-" * 30)
for i in range(1, 255):
    ip = f"{ag}.{i}"
    komut = f"ping -n 1 -w 300 {ip} > nul"
    if os.system(komut) == 0:   
        print("Aktif IP:", ip)