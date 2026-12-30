# MD5 Hash Cracker

Genererar 10 slumpade MD5-hashar och knäcker dem med Hashcat.

## Password policy
10 siffror [0-9], slumpade med `secrets`.

## Filer
- `safe-hash.py` – genererar hashar → `my_passwords.txt`
- `crack-hash.sh` – kör Hashcat med mask-attack
- `my_passwords.txt` – mina 10 hashar


![skärmdump](pwned.png)
