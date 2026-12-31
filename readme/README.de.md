<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="../docs/banner.png" width="860" alt="Behebt, dass Sekiro: Shadows Die Twice auf dem PC keinen Controller erkennt.">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>Behebt, dass Sekiro: Shadows Die Twice auf dem PC keinen Controller erkennt.</b><br>
  Eine einzige Datei, nichts einzustellen. Für PCs, auf denen nie ein Controller funktioniert, egal welchen man anschließt.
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
  <b>Deutsch</b> ·
  <a href="../readme/README.it.md">Italiano</a> ·
  <a href="../readme/README.pt.md">Português (Brasil)</a> ·
  <a href="../readme/README.ru.md">Русский</a> ·
  <a href="../readme/README.ja.md">日本語</a> ·
  <a href="../readme/README.ko.md">한국어</a> ·
  <a href="../readme/README.zh.md">简体中文</a> ·
  <a href="../readme/README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><b>Mod herunterladen</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose">Sag mir, ob es geklappt hat</a> ·
  <a href="https://ko-fi.com/adriamartin">Spenden</a>
</p>

## Ist das dein Problem?
Windows und andere Spiele sehen deinen Controller, aber Sekiro ignoriert ihn. Ein anderer Controller, Neuinstallieren oder Neuverbinden ändert nichts, und derselbe Controller funktioniert in Sekiro auf einem anderen PC.

## Installation
1. Lade `SekiroControllerFix.zip` unter [Releases](https://github.com/mrtinotano/SekiroControllerFix/releases/latest) herunter.
2. Entpacke `xinput1_3.dll` in den Ordner, in dem `sekiro.exe` liegt (Steam: Rechtsklick auf Sekiro > Verwalten > Lokale Dateien durchsuchen).
3. Spielen.

Zum Entfernen löschst du `xinput1_3.dll` aus diesem Ordner. Keine Spieldatei wird verändert. Der Name `dinput8.dll` wird nicht verwendet, daher verträgt es sich mit Mod Engine.

## Warum das passiert
Sekiro listet die DirectInput-Controller auf und fragt Windows (über WMI), welche davon Xbox-Controller sind, um diese über XInput zu lesen. Zwei Dinge am PC stören das:

- **Ein anderes Gerät meldet sich als Controller** (vJoy und andere virtuelle Controller, manche analoge Tastaturen, doppelte Einträge). Steht es an erster Stelle, öffnet das Spiel es und ignoriert deinen echten Controller.
- **Die WMI-Abfrage schlägt fehl.** Das Spiel öffnet den Xbox-Controller dann über DirectInput und reagiert nicht auf ihn.

Beides hängt vom PC ab, nicht vom Controller. Deshalb hilft es nicht, ihn zu wechseln.

## Was der Mod macht
- Er versteckt alle DirectInput-Controller vor dem Spiel. So kann kein anderes Gerät deinen Platz einnehmen, und die WMI-Abfrage wird nicht gebraucht.
- Er zeigt dem Spiel einen einzigen, immer verbundenen XInput-Controller und speist ihn mit dem, den du gerade benutzt. Du kannst ihn während des Spielens einschalten, abziehen oder wechseln.

## Getestet
| In Sekiro 1.06 | Reagiert der Controller? |
|---|---|
| Nichts simuliert, ohne Mod | ✅ Ja |
| Phantom-Controller, ohne Mod | ❌ Nein |
| Defekte WMI-Abfrage, ohne Mod | ❌ Nein |
| Beide Probleme, mit dem Fix | ✅ Ja |

Die Probleme wurden auf einem einzigen PC **simuliert**, mit kabelgebundenem Xbox-Controller und Steam Input. Wenn du den echten Fehler hast, ist [dein Bericht](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose) sehr willkommen, ob es geklappt hat oder nicht.

## Bekannte Einschränkungen
- PlayStation-, Switch- und andere Nicht-Xbox-Controller brauchen aktiviertes Steam Input für Sekiro.
- Er hilft nicht, wenn auch Windows oder Steam den Controller nicht sehen.
- Er lässt sich nicht mit einem anderen Mod kombinieren, der den Namen `xinput1_3.dll` benutzt.
- Die DLL ist nicht signiert, ein Virenscanner könnte sich also melden. Der Quellcode liegt hier, du kannst sie selbst bauen.

## Häufige Fragen
**Sekiro erkennt meinen Xbox-Controller nicht. Hilft dieser Mod?**<br>
Wenn Windows und andere Spiele den Controller sehen und nur Sekiro ihn ignoriert, ist das genau der Fall, für den dieser Mod gemacht ist.

**Funktioniert er mit PS4-, PS5- (DualSense) oder Switch-Pro-Controllern?**<br>
Über Steam Input: in Steam Rechtsklick auf Sekiro > Eigenschaften > Controller und aktivieren. Getestet wurde bisher nur mit einem Xbox-Controller.

**Woran erkenne ich, ob ein anderes Gerät schuld ist?**<br>
Drücke Win+R, gib `joy.cpl` ein und bestätige. Steht in der Liste etwas anderes als dein Controller, hört Sekiro womöglich auf dieses Gerät.

## Rückmeldung
Hat es geklappt oder nicht? [Öffne ein Issue](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose).

## Für Entwickler
| | |
|---|---|
| `src/` | Der Mod: eine C-Datei. `src/build.bat` baut ihn und führt seine Prüfungen aus. |
| `repro/` | Eine Test-DLL, die beide Probleme im Spiel simuliert und protokolliert, was das Spiel tut. |
| `tools/` | `readme.py` schreibt diese READMEs. |

## Unterstützung
Der Mod ist kostenlos. Wenn du dank ihm spielen kannst und dich bedanken möchtest, kannst du mir [auf Ko-fi einen Kaffee spendieren](https://ko-fi.com/adriamartin). Danke!

<a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>Von einem Fan gemacht, ohne Verbindung zu oder Unterstützung durch FromSoftware oder Activision.</sub>

<sub>Sekiro Controller funktioniert nicht PC, Sekiro erkennt Controller nicht, Sekiro Controller wird nicht erkannt, Sekiro Xbox Controller, Sekiro PS4 Controller, Sekiro PS5 Controller</sub>
