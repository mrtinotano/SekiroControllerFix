<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="docs/banner.png" width="860" alt="Fixes Sekiro: Shadows Die Twice not detecting any controller on PC.">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>Fixes Sekiro: Shadows Die Twice not detecting any controller on PC.</b><br>
  One file, nothing to configure. For the PCs where no controller ever works, whichever one you plug in.
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><img src="https://img.shields.io/github/v/release/mrtinotano/SekiroControllerFix?style=flat-square&label=mod&color=b3392f" alt="mod"></a>
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases"><img src="https://img.shields.io/github/downloads/mrtinotano/SekiroControllerFix/total?style=flat-square&color=4a4a4a" alt="downloads"></a>
  <img src="https://img.shields.io/badge/languages-11-4a4a4a?style=flat-square" alt="11">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/mrtinotano/SekiroControllerFix?style=flat-square&color=4a4a4a" alt="MIT"></a>
  <a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-support-FF5E5B?style=flat-square&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>
</p>

<p align="center">
  <b>English</b> ·
  <a href="readme/README.es.md">Español</a> ·
  <a href="readme/README.fr.md">Français</a> ·
  <a href="readme/README.de.md">Deutsch</a> ·
  <a href="readme/README.it.md">Italiano</a> ·
  <a href="readme/README.pt.md">Português (Brasil)</a> ·
  <a href="readme/README.ru.md">Русский</a> ·
  <a href="readme/README.ja.md">日本語</a> ·
  <a href="readme/README.ko.md">한국어</a> ·
  <a href="readme/README.zh.md">简体中文</a> ·
  <a href="readme/README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><b>Download the mod</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose">Tell me if it worked</a> ·
  <a href="https://ko-fi.com/adriamartin">Donate</a>
</p>

## Is this your problem?
Windows and other games see your controller, but Sekiro ignores it. Another controller, reinstalling or reconnecting changes nothing, and the same controller works in Sekiro on another PC.

## Install
1. Download `SekiroControllerFix.zip` from [Releases](https://github.com/mrtinotano/SekiroControllerFix/releases/latest).
2. Extract `xinput1_3.dll` into the folder where `sekiro.exe` is (Steam: right-click Sekiro > Manage > Browse local files).
3. Play.

To remove it, delete `xinput1_3.dll` from that folder. No game file is modified. It does not use the `dinput8.dll` name, so it can sit next to Mod Engine.

## Why it happens
Sekiro lists the DirectInput controllers and asks Windows (through WMI) which of them are Xbox controllers, to read those through XInput. Two things in the PC break that:

- **Another device registers as a controller** (vJoy and other virtual controllers, some analog keyboards, duplicated entries). If it comes first, the game opens it and ignores your real controller.
- **The WMI query fails.** The game then opens the Xbox controller through DirectInput and does not respond to it.

Both depend on the PC, not on the controller. That is why changing it does not help.

## What the mod does
- Hides every DirectInput controller from the game, so no other device can take your place and the WMI query is not needed.
- Shows the game one XInput controller that is always connected, and feeds it from the one you are using. You can turn it on, unplug it or switch to another while playing.

## Tested
| Inside Sekiro 1.06 | Does the controller respond? |
|---|---|
| Nothing simulated, without the mod | ✅ Yes |
| Phantom controller, without the mod | ❌ No |
| Broken WMI query, without the mod | ❌ No |
| Both problems, with the fix | ✅ Yes |

The problems were **simulated** on one PC, with a wired Xbox controller and Steam Input. If you have the real bug, [your report](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose) is very welcome, whether it worked or not.

## Known limitations
- PlayStation, Switch and other non-Xbox controllers need Steam Input enabled for Sekiro.
- It cannot help if Windows or Steam do not see the controller either.
- It cannot be combined with another mod that uses the `xinput1_3.dll` name.
- The DLL is not signed, so an antivirus may complain. The source is here and you can build it yourself.

## Frequently asked questions
**Sekiro does not detect my Xbox controller. Will this fix it?**<br>
If Windows and other games see the controller and only Sekiro ignores it, that is the case this mod is made for.

**Does it work with PS4, PS5 (DualSense) or Switch Pro controllers?**<br>
Through Steam Input: in Steam, right-click Sekiro > Properties > Controller and enable it. So far it has only been tested with an Xbox controller.

**How do I know if another device is the cause?**<br>
Press Win+R, type `joy.cpl` and press Enter. If the list shows anything besides your controller, that device may be the one Sekiro is listening to.

## Feedback
Did it work, or not? [Open an issue](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose).

## For developers
| | |
|---|---|
| `src/` | The mod: one C file. `src/build.bat` builds it and runs its checks. |
| `repro/` | A test DLL that simulates both problems inside the game and logs what the game does. |
| `tools/` | `readme.py` writes these READMEs. |

## Support
The mod is free. If it let you play and you want to thank the work, you can [buy me a coffee on Ko-fi](https://ko-fi.com/adriamartin). Thank you!

<a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>Fan-made, not affiliated with or endorsed by FromSoftware or Activision.</sub>

<sub>Sekiro controller not working, Sekiro not detecting controller, Sekiro controller fix PC, Sekiro Xbox controller not working, Sekiro PS4 controller, Sekiro PS5 DualSense, Sekiro gamepad not detected, Sekiro vJoy</sub>
