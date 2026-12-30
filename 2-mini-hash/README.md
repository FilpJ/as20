# MD5 Hash Cracker

Övning 2 i kursen **Applied Script (AS20)**. Här genereras 10 slumpmässiga sifferlösenord och deras MD5-hashar som ska ligga utanför vanliga rainbow tables. Hasharna knäcks därefter med Hashcat, och vi utmanar varandra genom att knäcka varandras hashlistor och skicka tillbaka beviset via Pull Request.

## Password policy
- Lösenorden består av **10 siffror** (`[0-9]`, `PWD_LGT = 10` i skriptet) – totalt **10 miljarder kombinationer** (`10^10`).
- Slumpningen görs med standardbibliotekets **`secrets`** (`secrets.choice`) istället för `random`, eftersom `random` (Mersenne Twister) är förutsägbar och inte avsedd för säkerhetskritisk slump.
- Skriptet skriver **endast ut de 10 MD5-hasharna**, en per rad, utan klartextlösenord eller extra text.

## Filer
- `safe-hash.py` – genererar 10 slumpmässiga MD5-hashar (använder `secrets`)
- `crack-hash.sh` – kör Hashcat med mask-attack (`-m 0` för MD5, `-a 3` för mask)
- `my_passwords.txt` – mina 10 genererade MD5-hashar (10 rader, enbart hashar)
- `pwned.png` – skärmdump från min labbpartner som visar att mina hashar blev knäckta (`Recovered: 10/10`)

## Körinstruktioner
Kör kommandona från katalogen `2-mini-hash/` (gå dit med `cd 2-mini-hash` från repo-roten).

### 1. Generera egna hashar
Skripten är körbara och har shebang, så de kan köras direkt (alternativt med `python3 safe-hash.py`):

```bash
chmod +x safe-hash.py crack-hash.sh
./safe-hash.py > my_passwords.txt
```

Kontrollera att filen består av exakt 10 rader:

```bash
wc -l my_passwords.txt
```

### 2. Knäck en hashfil med Hashcat
`crack-hash.sh` tar två valfria argument: `[HASH_FILE] [MASK]`. Utan argument används standardvärdena `mina_hashar.txt` och `?d?d?d?d?d` (5 siffror).

Körning mot en fil med 10-siffriga lösenord:

```bash
./crack-hash.sh my_passwords.txt '?d?d?d?d?d?d?d?d?d?d'
```

- **Argument 1** är sökvägen till filen med MD5-hashar (`my_passwords.txt`).
- **Argument 2** är masken – här `?d` tio gånger (`?d` × 10) eftersom lösenorden har 10 siffror. Sätt masken inom citattecken i bash så att `?` inte tolkas som ett wildcard.
- Skriptet kontrollerar först att `hashcat` är installerat, kör sedan mask-attacken och visar till sist de knäckta lösenorden med `hashcat --show`.
- Om Hashcat saknar OpenCL-drivrutin i en VirtualBox-VM (utan GPU) installeras CPU-stödet med: `sudo apt update && sudo apt install -y pocl-opencl-icd`.

## Rainbow tables och lösenordslängd (reflektion)
**Hur påverkar lösenordets längd sannolikheten att det finns i en rainbow table?**

Sannolikheten minskar kraftigt ju längre lösenordet är, eftersom sökutrymmet växer exponentiellt. För rent numeriska lösenord (`[0-9]`) multipliceras antalet kombinationer med 10 för varje extra siffra:
- 6 siffror = 1 miljon kombinationer
- 8 siffror = 100 miljoner kombinationer
- 10 siffror = 10 miljarder kombinationer

En rainbow table är en förgenererad tabell med begränsad lagringsstorlek (en kompromiss mellan lagringsutrymme och beräkningstid vid uppslagning). Kortare lösenord ryms ofta i tabellerna och kan slås upp direkt (t.ex. via CrackStation), medan längre lösenord som **10 siffror** ligger utanför vanliga gratis rainbow tables och i stället måste brute-forcas. Exakt gräns för var en tabell tar slut beror på tabellens lagringsstorlek och vilka tecken den täcker.

## Resultat – partnerns bevisbild (Pwned via Pull Request)
Min labbpartner (`YrsaS`) forkade repot, körde Hashcat mot mina hashar i `my_passwords.txt` och skickade tillbaka bevisbilden via **Pull Request #1**, som är mergad in i detta repo.

Skärmdumpen visar **Status: Cracked** och **Recovered: 10/10 (100.00%)** med masken `?d` × 10 (10 siffror) på cirka 20 sekunder:

![skärmdump](pwned.png)
