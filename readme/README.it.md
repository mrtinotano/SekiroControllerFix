<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="../docs/banner.png" width="860" alt="Risolve Sekiro: Shadows Die Twice che non rileva nessun controller su PC.">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>Risolve Sekiro: Shadows Die Twice che non rileva nessun controller su PC.</b><br>
  Un solo file, niente da configurare. Per i PC in cui nessun controller funziona mai, qualunque sia quello collegato.
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><img src="https://img.shields.io/github/v/release/mrtinotano/SekiroControllerFix?style=flat-square&label=mod&color=b3392f" alt="mod"></a>
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases"><img src="https://img.shields.io/github/downloads/mrtinotano/SekiroControllerFix/total?style=flat-square&color=4a4a4a" alt="downloads"></a>
  <img src="https://img.shields.io/badge/languages-11-4a4a4a?style=flat-square" alt="11">
  <a href="../LICENSE"><img src="https://img.shields.io/github/license/mrtinotano/SekiroControllerFix?style=flat-square&color=4a4a4a" alt="MIT"></a>
  <a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-support-FF5E5B?style=flat-square&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>
</p>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="../readme/README.es.md">Español</a> ·
  <a href="../readme/README.fr.md">Français</a> ·
  <a href="../readme/README.de.md">Deutsch</a> ·
  <b>Italiano</b> ·
  <a href="../readme/README.pt.md">Português (Brasil)</a> ·
  <a href="../readme/README.ru.md">Русский</a> ·
  <a href="../readme/README.ja.md">日本語</a> ·
  <a href="../readme/README.ko.md">한국어</a> ·
  <a href="../readme/README.zh.md">简体中文</a> ·
  <a href="../readme/README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><b>Scarica la mod</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose">Dimmi se ha funzionato</a> ·
  <a href="https://ko-fi.com/adriamartin">Dona</a>
</p>

## È questo il tuo problema?
Windows e gli altri giochi vedono il controller, ma Sekiro lo ignora. Cambiare controller, reinstallare o ricollegarlo non cambia nulla, e lo stesso controller funziona in Sekiro su un altro PC.

## Installazione
1. Scarica `SekiroControllerFix.zip` da [Releases](https://github.com/mrtinotano/SekiroControllerFix/releases/latest).
2. Estrai `xinput1_3.dll` nella cartella dove si trova `sekiro.exe` (Steam: clic destro su Sekiro > Gestisci > Sfoglia i file locali).
3. Gioca.

Per rimuoverla, elimina `xinput1_3.dll` da quella cartella. Nessun file del gioco viene modificato. Non usa il nome `dinput8.dll`, quindi può convivere con Mod Engine.

## Perché succede
Sekiro elenca i controller DirectInput e chiede a Windows (tramite WMI) quali sono controller Xbox, per leggere quelli tramite XInput. Due cose del PC rompono questo processo:

- **Un altro dispositivo si registra come controller** (vJoy e altri controller virtuali, alcune tastiere analogiche, voci duplicate). Se viene per primo, il gioco lo apre e ignora il tuo vero controller.
- **La richiesta WMI fallisce.** Il gioco apre allora il controller Xbox tramite DirectInput e non risponde.

Entrambe dipendono dal PC, non dal controller. Per questo cambiarlo non serve.

## Cosa fa la mod
- Nasconde al gioco tutti i controller DirectInput, così nessun altro dispositivo può prendere il tuo posto e la richiesta WMI non serve.
- Mostra al gioco un unico controller XInput sempre collegato e lo alimenta con quello che stai usando. Puoi accenderlo, scollegarlo o cambiarlo mentre giochi.

## Test
| Dentro Sekiro 1.06 | Il controller risponde? |
|---|---|
| Niente di simulato, senza la mod | ✅ Sì |
| Controller fantasma, senza la mod | ❌ No |
| Richiesta WMI guasta, senza la mod | ❌ No |
| Entrambi i problemi, con la correzione | ✅ Sì |

I problemi sono stati **simulati** su un solo PC, con un controller Xbox via cavo e Steam Input. Se hai il bug reale, [la tua esperienza](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose) è molto gradita, che abbia funzionato o no.

## Limiti noti
- I controller PlayStation, Switch e gli altri non Xbox richiedono Steam Input attivato per Sekiro.
- Non può aiutare se nemmeno Windows o Steam vedono il controller.
- Non si può combinare con un'altra mod che usa il nome `xinput1_3.dll`.
- La DLL non è firmata, quindi un antivirus potrebbe segnalarla. Il codice è qui e puoi compilarla da te.

## Domande frequenti
**Sekiro non rileva il mio controller Xbox. Questa mod risolve?**<br>
Se Windows e gli altri giochi vedono il controller e solo Sekiro lo ignora, è proprio il caso per cui è fatta questa mod.

**Funziona con i controller PS4, PS5 (DualSense) o Switch Pro?**<br>
Tramite Steam Input: in Steam, clic destro su Sekiro > Proprietà > Controller e attivalo. Per ora è stata provata solo con un controller Xbox.

**Come capisco se la colpa è di un altro dispositivo?**<br>
Premi Win+R, scrivi `joy.cpl` e premi Invio. Se nell'elenco compare qualcosa oltre al tuo controller, forse Sekiro sta ascoltando quel dispositivo.

## Riscontri
Ha funzionato o no? [Apri una issue](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose).

## Per gli sviluppatori
| | |
|---|---|
| `src/` | La mod: un solo file C. `src/build.bat` la compila ed esegue i suoi controlli. |
| `repro/` | Una DLL di prova che simula i due problemi dentro il gioco e registra cosa fa. |
| `tools/` | `readme.py` scrive questi README. |

## Sostegno
La mod è gratuita. Se ti ha permesso di giocare e vuoi ringraziare per il lavoro, puoi [offrirmi un caffè su Ko-fi](https://ko-fi.com/adriamartin). Grazie!

<a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>Creata da un fan, non affiliata a FromSoftware o Activision né approvata da loro.</sub>

<sub>Sekiro controller non funziona PC, Sekiro non rileva il controller, Sekiro non riconosce il controller, Sekiro controller Xbox, Sekiro controller PS4, Sekiro controller PS5</sub>
