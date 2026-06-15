import socket
import sys
from datetime import datetime

# ==========================================
# 1. CONFIGURATION DE LA CIBLE
# ==========================================
cible = "127.0.0.1"
ip_cible = socket.gethostbyname(cible)

print("-" * 50)
print(f"[*] Scan de la cible : {ip_cible}")
print(f"[*] Heure de début   : {datetime.now()}")
print("-" * 50)

ports_ouverts = []

# ==========================================
# 2. BOUCLE DE SCAN (TCP Connect Scan)
# ==========================================
try:
    for port in range(20, 1025):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)  # timeout 0.5s par port
        
        resultat = sock.connect_ex((ip_cible, port))
        
        if resultat == 0:
            print(f"[+] Port {port:5d} OUVERT")
            ports_ouverts.append(port)
        
        sock.close()

except KeyboardInterrupt:
    print("\n[!] Scan interrompu par l'utilisateur.")
    sys.exit()

except socket.error as e:
    print(f"[!] Erreur socket : {e}")
    sys.exit()

# ==========================================
# 3. RÉSUMÉ FINAL
# ==========================================
print("-" * 50)
print(f"[*] Scan terminé : {datetime.now()}")
print(f"[*] Ports ouverts trouvés : {len(ports_ouverts)}")
if ports_ouverts:
    print(f"[*] Liste : {ports_ouverts}")
print("-" * 50)
