<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="../docs/banner.jpg" width="860" alt="修复 PC 版《只狼：影逝二度》完全检测不到手柄的问题。">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>修复 PC 版《只狼：影逝二度》完全检测不到手柄的问题。</b><br>
  只有一个文件，无需任何设置。适用于无论接什么手柄都不起作用的电脑。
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
  <a href="../readme/README.ru.md">Русский</a> ·
  <a href="../readme/README.ja.md">日本語</a> ·
  <a href="../readme/README.ko.md">한국어</a> ·
  <b>简体中文</b> ·
  <a href="../readme/README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><b>下载 Mod</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose">告诉我是否有效</a> ·
  <a href="https://ko-fi.com/adriamartin">捐助</a>
</p>

## 你遇到的是这个问题吗？
Windows 和其他游戏都能识别手柄，只有《只狼》毫无反应。换手柄、重装游戏、重新连接都没有用，而同一个手柄在另一台电脑的《只狼》里却正常。

## 安装
1. 从 [Releases](https://github.com/mrtinotano/SekiroControllerFix/releases/latest) 下载 `SekiroControllerFix.zip`。
2. 把 `xinput1_3.dll` 解压到 `sekiro.exe` 所在的文件夹（Steam：右键《只狼》> 管理 > 浏览本地文件）。
3. 启动游戏。

要卸载，删除该文件夹里的 `xinput1_3.dll` 即可。不修改任何游戏文件。它不使用 `dinput8.dll` 这个文件名，因此可以与 Mod Engine 共存。

## 原因
《只狼》会列出 DirectInput 手柄，并通过 WMI 向 Windows 查询其中哪些是 Xbox 手柄，再用 XInput 读取它们。电脑上的两种情况会破坏这个过程：

- **有别的设备把自己注册成了手柄**（vJoy 等虚拟手柄、某些模拟轴键盘、重复的条目）。如果它排在第一位，游戏就会打开它，而忽略真正的手柄。
- **WMI 查询失败。** 游戏会改用 DirectInput 打开 Xbox 手柄，并且对它没有反应。

两者都取决于电脑，而不是手柄，所以换手柄没有用。

## Mod 做了什么
- 对游戏隐藏所有 DirectInput 手柄，这样别的设备无法占用你的位置，也不再需要 WMI 查询。
- 只向游戏提供一个始终连接的 XInput 手柄，并把你正在使用的手柄的输入传给它。游戏过程中可以随时开启、拔掉或更换手柄。

## 测试
| 在《只狼》1.06 中 | 手柄有反应吗？ |
|---|---|
| 不模拟问题，无 Mod | ✅ 有 |
| 虚假手柄，无 Mod | ❌ 没有 |
| WMI 查询损坏，无 Mod | ❌ 没有 |
| 两个问题同时存在，使用修复 | ✅ 有 |

这些问题是在一台电脑上**模拟**出来的，使用有线 Xbox 手柄和 Steam 输入。如果你真的遇到了这个 bug，无论是否有效，都欢迎[反馈结果](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose)。

## 已知限制
- PlayStation、Switch 等非 Xbox 手柄需要为《只狼》启用 Steam 输入。
- 如果 Windows 或 Steam 也看不到手柄，则无法解决。
- 不能与同样使用 `xinput1_3.dll` 文件名的其他 Mod 一起使用。
- DLL 没有数字签名，杀毒软件可能会报警。源代码就在这里，你可以自行编译。

## 常见问题
**《只狼》检测不到我的 Xbox 手柄，这个 Mod 能解决吗？**<br>
如果 Windows 和其他游戏都能看到手柄，只有《只狼》没有反应，这正是本 Mod 针对的情况。

**支持 PS4、PS5（DualSense）或 Switch Pro 手柄吗？**<br>
通过 Steam 输入支持：在 Steam 中右键《只狼》> 属性 > 控制器，将其启用。目前只用 Xbox 手柄测试过。

**怎样判断是不是别的设备造成的？**<br>
按 Win+R，输入 `joy.cpl` 并回车。如果列表里除了你的手柄还有别的东西，《只狼》可能正在读取那个设备。

## 反馈
有效还是无效？[提交一个 issue](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose)。

## 开发者
| | |
|---|---|
| `src/` | Mod 本体，只有一个 C 文件。`src/build.bat` 会编译并运行检查。 |
| `repro/` | 测试用 DLL，在游戏内模拟这两个问题并记录游戏的行为。 |
| `tools/` | `readme.py` 生成这些 README。 |

## 支持
Mod 是免费的。如果它让你玩上了游戏，想表示感谢，可以[在 Ko-fi 请我喝杯咖啡](https://ko-fi.com/adriamartin)。谢谢！

<a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>粉丝作品，与 FromSoftware 和 Activision 无关，也未获其认可。</sub>

<sub>只狼 手柄没反应, 只狼 手柄不能用, 只狼 检测不到手柄, 只狼 PC 手柄, 只狼 Xbox 手柄, 只狼 PS4 手柄, 只狼 PS5 手柄</sub>
