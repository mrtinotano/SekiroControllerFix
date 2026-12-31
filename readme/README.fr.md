<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="../docs/banner.png" width="860" alt="Corrige Sekiro: Shadows Die Twice qui ne détecte aucune manette sur PC.">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>Corrige Sekiro: Shadows Die Twice qui ne détecte aucune manette sur PC.</b><br>
  Un seul fichier, rien à configurer. Pour les PC où aucune manette ne fonctionne jamais, quelle que soit celle que vous branchez.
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
  <b>Français</b> ·
  <a href="../readme/README.de.md">Deutsch</a> ·
  <a href="../readme/README.it.md">Italiano</a> ·
  <a href="../readme/README.pt.md">Português (Brasil)</a> ·
  <a href="../readme/README.ru.md">Русский</a> ·
  <a href="../readme/README.ja.md">日本語</a> ·
  <a href="../readme/README.ko.md">한국어</a> ·
  <a href="../readme/README.zh.md">简体中文</a> ·
  <a href="../readme/README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><b>Télécharger le mod</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose">Dites-moi si ça a marché</a> ·
  <a href="https://ko-fi.com/adriamartin">Faire un don</a>
</p>

## Est-ce votre problème ?
Windows et les autres jeux voient votre manette, mais Sekiro l'ignore. Changer de manette, réinstaller ou rebrancher ne change rien, et la même manette fonctionne dans Sekiro sur un autre PC.

## Installation
1. Téléchargez `SekiroControllerFix.zip` depuis [Releases](https://github.com/mrtinotano/SekiroControllerFix/releases/latest).
2. Extrayez `xinput1_3.dll` dans le dossier où se trouve `sekiro.exe` (Steam : clic droit sur Sekiro > Gérer > Parcourir les fichiers locaux).
3. Jouez.

Pour le retirer, supprimez `xinput1_3.dll` de ce dossier. Aucun fichier du jeu n'est modifié. Il n'utilise pas le nom `dinput8.dll` et peut donc cohabiter avec Mod Engine.

## Pourquoi cela arrive
Sekiro liste les manettes DirectInput et demande à Windows (via WMI) lesquelles sont des manettes Xbox, pour lire celles-ci via XInput. Deux choses propres au PC cassent ce processus :

- **Un autre périphérique se déclare comme manette** (vJoy et autres manettes virtuelles, certains claviers analogiques, entrées en double). S'il arrive en premier, le jeu l'ouvre et ignore votre vraie manette.
- **La requête WMI échoue.** Le jeu ouvre alors la manette Xbox via DirectInput et n'y réagit pas.

Les deux dépendent du PC, pas de la manette. C'est pourquoi en changer ne sert à rien.

## Ce que fait le mod
- Il cache au jeu toutes les manettes DirectInput : aucun autre périphérique ne peut prendre votre place et la requête WMI devient inutile.
- Il présente au jeu une seule manette XInput toujours connectée, alimentée par celle que vous utilisez. Vous pouvez l'allumer, la débrancher ou en changer en pleine partie.

## Tests
| Dans Sekiro 1.06 | La manette répond-elle ? |
|---|---|
| Rien de simulé, sans le mod | ✅ Oui |
| Manette fantôme, sans le mod | ❌ Non |
| Requête WMI cassée, sans le mod | ❌ Non |
| Les deux problèmes, avec le correctif | ✅ Oui |

Les problèmes ont été **simulés** sur un seul PC, avec une manette Xbox filaire et Steam Input. Si vous avez le vrai bug, [votre retour](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose) est le bienvenu, que ça ait marché ou non.

## Limites connues
- Les manettes PlayStation, Switch et autres que Xbox nécessitent Steam Input activé pour Sekiro.
- Il ne peut rien faire si Windows ou Steam ne voient pas non plus la manette.
- Il ne peut pas être combiné avec un autre mod utilisant le nom `xinput1_3.dll`.
- La DLL n'est pas signée, un antivirus peut donc réagir. Le code source est ici et vous pouvez la compiler vous-même.

## Questions fréquentes
**Sekiro ne détecte pas ma manette Xbox. Ce mod règle-t-il le problème ?**<br>
Si Windows et les autres jeux voient la manette et que seul Sekiro l'ignore, c'est exactement le cas pour lequel ce mod est fait.

**Fonctionne-t-il avec les manettes PS4, PS5 (DualSense) ou Switch Pro ?**<br>
Via Steam Input : dans Steam, clic droit sur Sekiro > Propriétés > Manette, puis activez-le. Pour l'instant, il n'a été testé qu'avec une manette Xbox.

**Comment savoir si un autre périphérique est en cause ?**<br>
Appuyez sur Win+R, tapez `joy.cpl` et validez. Si la liste affiche autre chose que votre manette, c'est peut-être ce périphérique que Sekiro écoute.

## Retours
Ça a marché, ou pas ? [Ouvrez une issue](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose).

## Pour les développeurs
| | |
|---|---|
| `src/` | Le mod : un seul fichier C. `src/build.bat` le compile et lance ses vérifications. |
| `repro/` | Une DLL de test qui simule les deux problèmes dans le jeu et note ce qu'il fait. |
| `tools/` | `readme.py` écrit ces README. |

## Soutien
Le mod est gratuit. S'il vous a permis de jouer et que vous voulez remercier ce travail, vous pouvez [m'offrir un café sur Ko-fi](https://ko-fi.com/adriamartin). Merci !

<a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>Créé par un fan, sans lien avec FromSoftware ni Activision, ni approbation de leur part.</sub>

<sub>Sekiro manette ne fonctionne pas PC, Sekiro manette non détectée, Sekiro ne reconnaît pas la manette, Sekiro manette Xbox, Sekiro manette PS4, Sekiro manette PS5</sub>
