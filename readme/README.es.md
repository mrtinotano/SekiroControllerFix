<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="../docs/banner.png" width="860" alt="Arregla que Sekiro: Shadows Die Twice no detecte ningún mando en PC.">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>Arregla que Sekiro: Shadows Die Twice no detecte ningún mando en PC.</b><br>
  Un solo archivo, sin nada que configurar. Para los PC en los que nunca funciona ningún mando, conectes el que conectes.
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
  <b>Español</b> ·
  <a href="../readme/README.fr.md">Français</a> ·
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
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><b>Descargar el mod</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose">Cuéntame si te ha funcionado</a> ·
  <a href="https://ko-fi.com/adriamartin">Donar</a>
</p>

## ¿Es este tu problema?
Windows y otros juegos ven tu mando, pero Sekiro lo ignora. Cambiar de mando, reinstalar o reconectar no sirve de nada, y ese mismo mando funciona en Sekiro en otro PC.

## Instalar
1. Descarga `SekiroControllerFix.zip` desde [Releases](https://github.com/mrtinotano/SekiroControllerFix/releases/latest).
2. Extrae `xinput1_3.dll` en la carpeta donde está `sekiro.exe` (Steam: clic derecho en Sekiro > Administrar > Ver archivos locales).
3. Juega.

Para quitarlo, borra `xinput1_3.dll` de esa carpeta. No modifica ningún archivo del juego. No usa el nombre `dinput8.dll`, así que puede convivir con Mod Engine.

## Por qué ocurre
Sekiro lista los mandos DirectInput y pregunta a Windows (por WMI) cuáles son de Xbox, para leer esos por XInput. Hay dos cosas del PC que rompen ese proceso:

- **Otro dispositivo se registra como mando** (vJoy y otros mandos virtuales, algunos teclados analógicos, entradas duplicadas). Si sale el primero, el juego lo abre e ignora tu mando real.
- **La consulta WMI falla.** El juego abre entonces el mando de Xbox por DirectInput y no le hace caso.

Las dos dependen del PC, no del mando. Por eso cambiarlo no sirve.

## Qué hace el mod
- Oculta al juego todos los mandos DirectInput, así ningún otro dispositivo puede ocupar tu puesto y la consulta WMI no hace falta.
- Le muestra al juego un único mando XInput siempre conectado y lo alimenta con el que estés usando. Puedes encenderlo, desenchufarlo o cambiar a otro mientras juegas.

## Pruebas
| Dentro de Sekiro 1.06 | ¿Responde el mando? |
|---|---|
| Nada simulado, sin el mod | ✅ Sí |
| Mando fantasma, sin el mod | ❌ No |
| Consulta WMI rota, sin el mod | ❌ No |
| Los dos problemas, con el arreglo | ✅ Sí |

Los problemas se **simularon** en un solo PC, con un mando de Xbox por cable y Steam Input. Si sufres el bug real, [tu experiencia](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose) ayuda mucho, te haya funcionado o no.

## Limitaciones conocidas
- Los mandos de PlayStation, Switch y otros que no son de Xbox necesitan Steam Input activado para Sekiro.
- No sirve si Windows o Steam tampoco ven el mando.
- No se puede combinar con otro mod que use el nombre `xinput1_3.dll`.
- La DLL no está firmada, así que un antivirus puede quejarse. El código está aquí y puedes compilarla tú.

## Preguntas frecuentes
**Sekiro no detecta mi mando de Xbox. ¿Esto lo arregla?**<br>
Si Windows y otros juegos ven el mando y solo Sekiro lo ignora, ese es justo el caso para el que está hecho este mod.

**¿Funciona con mandos de PS4, PS5 (DualSense) o Switch Pro?**<br>
A través de Steam Input: en Steam, clic derecho en Sekiro > Propiedades > Mando y actívalo. Por ahora solo se ha probado con un mando de Xbox.

**¿Cómo sé si la culpa es de otro dispositivo?**<br>
Pulsa Win+R, escribe `joy.cpl` y pulsa Intro. Si en la lista aparece algo además de tu mando, puede que Sekiro le esté haciendo caso a ese dispositivo.

## Opiniones
¿Te ha funcionado o no? [Abre un issue](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose).

## Para desarrolladores
| | |
|---|---|
| `src/` | El mod: un archivo en C. `src/build.bat` lo compila y ejecuta sus comprobaciones. |
| `repro/` | Una DLL de prueba que simula los dos problemas dentro del juego y registra lo que hace. |
| `tools/` | `readme.py` escribe estos README. |

## Apoyo
El mod es gratis. Si te ha permitido jugar y quieres agradecer el trabajo, puedes [invitarme a un café en Ko-fi](https://ko-fi.com/adriamartin). ¡Gracias!

<a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>Hecho por un fan, sin relación con FromSoftware ni Activision ni respaldo suyo.</sub>

<sub>Sekiro no detecta el mando, Sekiro mando no funciona PC, Sekiro no reconoce el mando, solución mando Sekiro, Sekiro mando Xbox, Sekiro mando PS4, Sekiro mando PS5</sub>
