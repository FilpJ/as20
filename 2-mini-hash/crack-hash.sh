#!/bin/bash
# Enkelt script för MD5-hashcracking med hashcat

# Användning: ./crack-hash.sh [HASH_FILE] [MASK]

# Standardinställningar
HASH_FILE="${1:-mina_hashar.txt}"	# 1: sökväg till fil med hashes
MASK="${2:-?d?d?d?d?d}"				# 2: antalet siffror för försök (mask)
HASH_TYPE="0"						# 0=MD5 hash mode
ATTACK_MODE="3"						# Använd Mask attack

# Kontrollera att Hashcat är installerat
if ! command -v hashcat &> /dev/null; then
	echo "ERROR: Hashcat är ej installerat!"
	echo "installera med: sudo apt install hashcat"
	exit 1
fi

echo "=== Hashcat Professional MD5 Cracker v1337 ==="
hashcat --version | head -n 1
echo "=================="
echo "[*] Startar Hashcat..."
echo "=================="

# Kör Hashcat
hashcat -m "$HASH_TYPE" -a "$ATTACK_MODE" "$HASH_FILE" "$MASK" -O -w 3 --force

echo "[!] Knäckta lösenord (--show):"
echo "=================="
hashcat -m "$HASH_TYPE" "$HASH_FILE" --show --force
echo "=================="
echo "[*] Hashcat körning slutförd! Allt OK!"
