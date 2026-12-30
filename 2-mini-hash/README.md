# MD5 Hash Cracker

Övning 2 i kursen **Applied Script (AS20)**. Här genereras 10 slumpmässiga sifferlösenord och deras MD5-hashar som ska ligga utanför vanliga rainbow tables. Hasharna knäcks därefter med Hashcat, och vi utmanar varandra genom att knäcka varandras hashlistor och skicka tillbaka beviset via Pull Request.

## Password policy
- Lösenorden består av **10 siffror** (`[0-9]`, `PWD_LGT = 10` i skriptet) – totalt **10 miljarder kombinationer** (`10^10`).
- Slumpningen görs med standardbibliotekets **`secrets`** (`secrets.choice`) istället för `random`, eftersom `random` (Mersenne Twister) är förutsägbar och inte avsedd för säkerhetskritisk slump.
- Skriptet skriver **endast ut de 10 MD5-hasharna**, en per rad, utan klartextlösenord eller extra text.

## Filer
- `safe-hash.py` – genererar 10 slumpmässiga MD5-hashar (använder `secrets`)
- `crack-hash.sh` – kör Hashcat med mask-attack (`-m 0` för MD5, `-a 3` för mask)
- `solve-pin2.py` – bonus 1: brute-force-lösare för SSM-PIN2 (`SHA1(MD5(pin))` över råa bytes)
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

---

## Bonus 1: SSM-PIN2 (upprepad hashning och begränsad nyckelrymd)

Utmaning: [Pin2 – Säkerhets-SM](https://sakerhetssm.se/challenges/pin2) (arkiverad tjänst: `http://ssmarkiv.ctfchall.se:40144`).

### Algoritmanalys (källkod i webbläsaren / `func.js`)
Sidans JavaScript i `func.js` innehåller två medvetna namnfällor:

```javascript
var correctHash = "724fbb027396e86ab68c116ad40fb9b6ebba09fb";
var sha1 = CryptoJS.MD5;
var md5 = CryptoJS.SHA1;

function verifyPin(pin) {
    return md5(sha1(pin)).toString() === correctHash;
}
```

1. **Variabelnamnen är omkastade:** `sha1` pekar på `CryptoJS.MD5` och `md5` pekar på `CryptoJS.SHA1`. Trots namnet körs alltså **MD5 först (innerst)** och **SHA-1 därefter (ytterst)**. Att `correctHash` är 40 hex-tecken (160 bitar) bekräftar att slutresultatet är en SHA-1-hash.
2. **CryptoJS `WordArray` (råa bytes, inte hex-sträng):** `CryptoJS.MD5(pin)` returnerar ett `WordArray`-objekt med de 16 råa digest-byten. När det skickas vidare till `CryptoJS.SHA1(...)` hashar CryptoJS dessa råa bytes, inte den 32 tecken långa hex-strängen. Algoritmen blir därför:
   ```
   resultat = SHA1_hex( MD5_raw(pin) )
   ```
3. **Begränsad nyckelrymd (mask):** I `start()` testas `verifyPin(input)` när `input.length >= 6` på en sifferpanel med knapparna `0`–`9`. Indatan är alltså en numerisk PIN-kod på **6 siffror** (`000000`–`999999`, inklusive inledande nollor), vilket ger ett sökutrymme på `10^6 = 1 000 000` kombinationer. Upprepad hashning hindrar rainbow tables men gör inget för att förhindra brute force när nyckelrymden är bara en miljon PIN-koder.
4. **Flagghantering i `func.js`:** Vid `CORRECT!` anropas `fetch("CkEiORRyWcQZnJml9TFy_" + input)`. Rätt PIN ger HTTP `200` och flaggan, fel PIN ger HTTP `404`.

### Skript: `solve-pin2.py`
Skriptet tar målhashen som argument (**inget PIN eller facit är hårdkodat**) och söker igenom siffermasken. Som standard testas 6 siffror; `--min-length` och `--max-length` kan användas för andra längder. Med `--verify-base` verifieras den hittade PIN-koden direkt mot utmaningens server.

```bash
chmod +x solve-pin2.py
./solve-pin2.py 724fbb027396e86ab68c116ad40fb9b6ebba09fb --verify-base http://ssmarkiv.ctfchall.se:40144
```

Argument och exit-koder:
- `target_hash` (obligatorisk): 40 hex-tecken (SHA-1). Ogiltigt format ger tydligt felmeddelande och exit-kod `2`.
- `--min-length` / `--max-length`: intervall för PIN-längd (standard `6`–`6`, max `10`). `--min-length` större än `--max-length` ger exit-kod `2`.
- `--verify-base` (valfri): bas-URL till utmaningen för live-verifiering av hittad PIN.
- Exit-koder: `0` = PIN hittad (och verifierad om `--verify-base` angavs), `1` = ingen matchning i sökutrymmet eller avvisad av servern, `2` = felaktiga argument.

### Verifierad körning (live)
Faktisk utskrift från körningen ovan:

```text
[*] Target hash : 724fbb027396e86ab68c116ad40fb9b6ebba09fb
[*] Algorithm   : SHA1(raw_MD5(pin))
[*] PIN lengths : 6..6 digits (1000000 candidates)
[*] Tested 685408 candidates in 2.351s (291,559 hashes/s)
[+] PIN found: 685407
[*] Remote verification GET http://ssmarkiv.ctfchall.se:40144/CkEiORRyWcQZnJml9TFy_685407
    HTTP 200: cratectf{hashi_bashi_pumpkin_juice}
```

- **Hittad PIN-kod:** `685407`
- **Verifiering:** Servern svarade `HTTP 200` med flaggan `cratectf{hashi_bashi_pumpkin_juice}` (en felaktig PIN ger `HTTP 404`).
- **Negativt test:** En ogiltig hash som `0000...0000` sökte igenom hela utrymmet (1 000 000 kandidater på ~3,3 s) och avslutades korrekt med exit-kod `1` utan träff.
