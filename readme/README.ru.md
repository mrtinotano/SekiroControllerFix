<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="../docs/banner.png" width="860" alt="Исправляет ошибку, из-за которой Sekiro: Shadows Die Twice на ПК не видит ни один геймпад.">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>Исправляет ошибку, из-за которой Sekiro: Shadows Die Twice на ПК не видит ни один геймпад.</b><br>
  Один файл, настраивать ничего не нужно. Для компьютеров, на которых не работает никакой геймпад, какой ни подключи.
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
  <a href="../readme/README.it.md">Italiano</a> ·
  <a href="../readme/README.pt.md">Português (Brasil)</a> ·
  <b>Русский</b> ·
  <a href="../readme/README.ja.md">日本語</a> ·
  <a href="../readme/README.ko.md">한국어</a> ·
  <a href="../readme/README.zh.md">简体中文</a> ·
  <a href="../readme/README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><b>Скачать мод</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose">Расскажите, помогло ли</a> ·
  <a href="https://ko-fi.com/adriamartin">Поддержать</a>
</p>

## Это ваша проблема?
Windows и другие игры видят геймпад, а Sekiro его игнорирует. Другой геймпад, переустановка или переподключение ничего не меняют, а на другом ПК этот же геймпад в Sekiro работает.

## Установка
1. Скачайте `SekiroControllerFix.zip` в разделе [Releases](https://github.com/mrtinotano/SekiroControllerFix/releases/latest).
2. Распакуйте `xinput1_3.dll` в папку, где лежит `sekiro.exe` (Steam: правый клик по Sekiro > Управление > Просмотреть локальные файлы).
3. Играйте.

Чтобы удалить мод, удалите `xinput1_3.dll` из этой папки. Файлы игры не изменяются. Имя `dinput8.dll` не используется, поэтому мод уживается с Mod Engine.

## Почему это происходит
Sekiro получает список геймпадов DirectInput и спрашивает у Windows (через WMI), какие из них от Xbox, чтобы читать их через XInput. На некоторых ПК этому мешают две вещи:

- **Другое устройство выдаёт себя за геймпад** (vJoy и другие виртуальные геймпады, некоторые аналоговые клавиатуры, дублирующиеся записи). Если оно идёт первым, игра открывает его и игнорирует настоящий геймпад.
- **Запрос WMI завершается ошибкой.** Тогда игра открывает геймпад Xbox через DirectInput и не реагирует на него.

Обе причины связаны с ПК, а не с геймпадом. Поэтому его замена не помогает.

## Что делает мод
- Скрывает от игры все геймпады DirectInput: другое устройство не займёт ваше место, а запрос WMI становится не нужен.
- Показывает игре один всегда подключённый геймпад XInput и передаёт в него данные того, которым вы пользуетесь. Его можно включать, отключать и менять прямо во время игры.

## Проверка
| В Sekiro 1.06 | Геймпад реагирует? |
|---|---|
| Без имитации, без мода | ✅ Да |
| Фантомный геймпад, без мода | ❌ Нет |
| Сломанный запрос WMI, без мода | ❌ Нет |
| Обе проблемы, с исправлением | ✅ Да |

Проблемы были **сымитированы** на одном ПК, с проводным геймпадом Xbox и Steam Input. Если у вас настоящая ошибка, [напишите о результате](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose), помогло или нет.

## Известные ограничения
- Для геймпадов PlayStation, Switch и других, кроме Xbox, нужно включить Steam Input для Sekiro.
- Мод не поможет, если геймпад не видят и Windows или Steam.
- Его нельзя совместить с другим модом, использующим имя `xinput1_3.dll`.
- DLL не подписана, поэтому антивирус может ругаться. Исходный код здесь, её можно собрать самостоятельно.

## Частые вопросы
**Sekiro не видит мой геймпад Xbox. Мод поможет?**<br>
Если Windows и другие игры видят геймпад, а игнорирует его только Sekiro, мод сделан именно для этого случая.

**Работает ли он с геймпадами PS4, PS5 (DualSense) или Switch Pro?**<br>
Через Steam Input: в Steam правый клик по Sekiro > Свойства > Контроллер, затем включите его. Пока мод проверен только с геймпадом Xbox.

**Как понять, что виновато другое устройство?**<br>
Нажмите Win+R, введите `joy.cpl` и нажмите Enter. Если в списке есть что-то кроме вашего геймпада, возможно, Sekiro слушает именно это устройство.

## Отзывы
Помогло или нет? [Создайте issue](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose).

## Для разработчиков
| | |
|---|---|
| `src/` | Мод: один файл на C. `src/build.bat` собирает его и запускает проверки. |
| `repro/` | Тестовая DLL, которая имитирует обе проблемы в игре и записывает её действия. |
| `tools/` | `readme.py` создаёт эти README. |

## Поддержка
Мод бесплатный. Если он помог вам поиграть и вы хотите поблагодарить за работу, можно [угостить меня кофе на Ko-fi](https://ko-fi.com/adriamartin). Спасибо!

<a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>Фанатский проект, не связан с FromSoftware и Activision и не одобрен ими.</sub>

<sub>Sekiro не видит геймпад, Sekiro не работает геймпад ПК, Sekiro не видит джойстик, Sekiro геймпад Xbox, Sekiro геймпад PS4, Sekiro DualSense</sub>
