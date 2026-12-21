# Övning 3 – AV/EDR malware test (Windows)

Ett Python-script som testar om Windows Defender (AV/EDR) upptäcker den ofarliga **EICAR-teststrängen**, samt ett PowerShell-script som hämtar detektionen från Defenders händelselogg.

## Syfte
- Verifiera att antivirusskyddet reagerar på en känd malware-signatur.
- Beräkna filens SHA-256 (IOC) och länka till VirusTotal.
- Bevisa detektionen via telemetri (Event ID 1116/1117).

## Filer
| Fil | Beskrivning |
| --- | --- |
| `av-test.py` | Kontrollerar OS, skapar EICAR-filen, skriver ut SHA-256 + VirusTotal-länk och kollar om AV tagit bort filen |
| `get-telemetry.ps1` | Hämtar Defender-detektioner och Event ID 1116/1117 |
| `dump.png`, `threats.png` | Skärmdumpar av körningarna |

## Krav
- Windows med aktivt Windows Defender (real-time protection på)
- Python 3.8+
- PowerShell (admin kan krävas för loggarna)

## Användning
```powershell
python av-test.py
.\get-telemetry.ps1
```
Blockeras scriptet av execution policy: `Set-ExecutionPolicy -Scope Process Bypass`

Exit-koder för `av-test.py`: `0` = AV reagerade, `1` = fel/fel OS, `2` = AV reagerade inte.

## Hur det fungerar
1. Avbryter om OS inte är Windows (`platform.system()`).
2. Skriver EICAR-strängen till `av_test.txt`.
3. Beräknar SHA-256 med `hashlib` och skriver ut en VirusTotal-länk.
4. Väntar 3 sekunder så att Defender hinner agera.
5. Försöker läsa filen. Går det inte (borttagen/karantän) fungerar skyddet.
6. `get-telemetry.ps1` hämtar loggposterna som bevis.

## Resultat
- **Hotnamn som loggades:** `Virus:DOS/EICAR_Test_File` *(verifiera mot threats.png)*
- **Åtgärd:** `<Quarantine / Remove – fyll i från loggen>`
- **SHA-256:** `275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f`

### Skärmdumpar
Körning av `av-test.py`:

![av-test.py körning](dump.png)

Detektion i Windows Defender:

![Defender-detektion](threats.png)

## Säkerhet
- EICAR är helt ofarlig men triggar larm. Kör inte i miljöer med central SOC/XDR-övervakning.
- EICAR-strängen är delad i två delar i koden så att själva scriptet inte flaggas av AV/ClamAV.
- Inga hemligheter eller API-nycklar finns i repot.

## Bonus (ta bort det du inte gjort)
- **Bonus 1:** `vt_lookup.py` slår upp en SHA-256 via VirusTotal API. Nyckeln läses från `VT_API_KEY`.
- **Bonus 2:** `.github/workflows/malware-scan.yml` kör ClamAV vid push/PR. Ruleset på `main` kräver PR och godkänd statuscheck.
