```text
                                                    
        .o.        .oooooo..o   .oooo.     .oooo.   
       .888.      d8P'    `Y8 .dP""Y88b   d8P'`Y8b  
      .8"888.     Y88bo.            ]8P' 888    888 
     .8' `888.     `"Y8888o.      .d8P'  888    888 
    .88ooo8888.        `"Y88b   .dP'     888    888 
   .8'     `888.  oo     .d8P .oP     .o `88b  d88' 
  o88o     o8888o 8""88888P'  8888888888  `Y8bd8P'  
                                                    
```                                                  
[+-+-+-+-+-+-+-+-+-Mina AS20 Skript-+-+-+-+-+-+-+-+-+]

---

Det här repot innehåller mina lösningar för **övning 1–3** i kursen **Applied Script (AS20)** på Frans Schartaus Handelsinstitut. Varje övning ligger i sin egen katalog med egen `README.md` och dokumenterande skärmdumpar.

## Övningar i repot

| Katalog | Övning | Innehåll |
| --- | --- | --- |
| [`1-mini-linux/`](./1-mini-linux/) | Övning 1 – Ladda upp script till GitHub | Bash-skript (`script.sh`) som samlar in användar-, system-, hårdvaru- och nätverksinformation i Linux. Innehåller `.gitignore` som blockerar `*.txt` samt skärmdump (`dump.png`). |
| [`2-mini-hash/`](./2-mini-hash/) | Övning 2 – MD5 Hash Cracker med Hashcat | Genererar 10 MD5-hashar med kryptografisk slump (`safe-hash.py`) och knäcker dem med Hashcat (`crack-hash.sh`). Innehåller även mina hashar (`my_passwords.txt`) och partnerns inmergade bevisbild (`pwned.png`). |
| [`3-mini-edr/`](./3-mini-edr/) | Övning 3 – AV/EDR malware test i Windows | Testar Windows Defender mot EICAR-testsignaturen (`av-test.py`) och hämtar Defender-telemetri via PowerShell (`get-telemetry.ps1`). Resultat, hotnamn och åtgärd dokumenteras i katalogens README. |
