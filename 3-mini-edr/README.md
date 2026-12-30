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
- **Hotnamn som loggades:** `Virus:DOS/EICAR_Test_File` (EICAR-testsignaturen, kategori `Virus` med alertnivå `Severe` i Windows Security).
- **Åtgärd som loggades:** **Quarantined** (karantän) – Windows Defender karantänsatte filen `av_test.txt`. I Windows Security visas **"Threat quarantined"** med status **"Quarantined"** (`threats.png`), och `av-test.py` bekräftade att filen inte längre kunde läsas (`[!!!] AV has removed or quarantined the file.` i `dump.png`).
- **Loggkanal och Event ID:** Händelserna loggas i `Microsoft-Windows-Windows Defender/Operational` under Event ID `1116` (malware upptäckt) och `1117` (åtgärd vidtagen, t.ex. karantän), som hämtas med `get-telemetry.ps1`.
- **SHA-256:** `275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f`

### Skärmdumpar
Körning av `av-test.py`:

![av-test.py körning](dump.png)

Detektion i Windows Defender (Threat quarantined / Quarantined):

![Defender-detektion](threats.png)
