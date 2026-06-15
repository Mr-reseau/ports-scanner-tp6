# ports-scanner-tp6

Un petit projet Python pour scanner une plage de ports TCP sur une adresse IP ou un nom d'hôte.

## Utilisation

```powershell
python port_scanner.py 192.168.1.10 --start 1 --end 1024 --timeout 1.0
```

### Arguments

- `target` : adresse IP ou nom d'hôte à scanner.
- `--start` : premier port de la plage (par défaut `1`).
- `--end` : dernier port de la plage (par défaut `1024`).
- `--timeout` : délai en secondes pour chaque test de connexion (par défaut `1.0`).

## Exemple

```powershell
python port_scanner.py example.com --start 20 --end 80
```
