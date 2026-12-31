<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="../docs/banner.png" width="860" alt="修正 PC 版《隻狼：暗影雙死》完全偵測不到控制器的問題。">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>修正 PC 版《隻狼：暗影雙死》完全偵測不到控制器的問題。</b><br>
  只有一個檔案，不需任何設定。適用於不管接哪支控制器都沒有作用的電腦。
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
  <a href="../readme/README.zh.md">简体中文</a> ·
  <b>繁體中文</b>
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><b>下載 Mod</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose">告訴我是否有效</a> ·
  <a href="https://ko-fi.com/adriamartin">贊助</a>
</p>

## 你遇到的是這個問題嗎？
Windows 和其他遊戲都能辨識控制器，只有《隻狼》毫無反應。換控制器、重新安裝、重新連接都沒有用，而同一支控制器在另一台電腦的《隻狼》裡卻正常。

## 安裝
1. 從 [Releases](https://github.com/mrtinotano/SekiroControllerFix/releases/latest) 下載 `SekiroControllerFix.zip`。
2. 把 `xinput1_3.dll` 解壓縮到 `sekiro.exe` 所在的資料夾（Steam：在《隻狼》上按右鍵 > 管理 > 瀏覽本機檔案）。
3. 啟動遊戲。

要移除，刪除該資料夾裡的 `xinput1_3.dll` 即可。不修改任何遊戲檔案。它不使用 `dinput8.dll` 這個檔名，因此可以和 Mod Engine 共存。

## 原因
《隻狼》會列出 DirectInput 控制器，並透過 WMI 向 Windows 查詢其中哪些是 Xbox 控制器，再用 XInput 讀取它們。電腦上的兩種情況會破壞這個過程：

- **有別的裝置把自己註冊成控制器**（vJoy 等虛擬控制器、某些類比鍵盤、重複的項目）。如果它排在第一位，遊戲就會開啟它，而忽略真正的控制器。
- **WMI 查詢失敗。** 遊戲會改用 DirectInput 開啟 Xbox 控制器，並且對它沒有反應。

兩者都取決於電腦，而不是控制器，所以換控制器沒有用。

## Mod 做了什麼
- 對遊戲隱藏所有 DirectInput 控制器，這樣別的裝置無法占用你的位置，也不再需要 WMI 查詢。
- 只向遊戲提供一支始終連接的 XInput 控制器，並把你正在使用的控制器的輸入傳給它。遊戲途中可以隨時開啟、拔除或更換控制器。

## 測試
| 在《隻狼》1.06 中 | 控制器有反應嗎？ |
|---|---|
| 不模擬問題，無 Mod | ✅ 有 |
| 虛假控制器，無 Mod | ❌ 沒有 |
| WMI 查詢損壞，無 Mod | ❌ 沒有 |
| 兩個問題同時存在，使用修正 | ✅ 有 |

這些問題是在一台電腦上**模擬**出來的，使用有線 Xbox 控制器和 Steam 輸入。如果你真的遇到這個 bug，無論是否有效，都歡迎[回報結果](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose)。

## 已知限制
- PlayStation、Switch 等非 Xbox 控制器需要為《隻狼》啟用 Steam 輸入。
- 如果 Windows 或 Steam 也看不到控制器，則無法解決。
- 不能與同樣使用 `xinput1_3.dll` 檔名的其他 Mod 一起使用。
- DLL 沒有數位簽章，防毒軟體可能會警告。原始碼就在這裡，你可以自行編譯。

## 常見問題
**《隻狼》偵測不到我的 Xbox 控制器，這個 Mod 能解決嗎？**<br>
如果 Windows 和其他遊戲都能看到控制器，只有《隻狼》沒有反應，這正是本 Mod 針對的情況。

**支援 PS4、PS5（DualSense）或 Switch Pro 控制器嗎？**<br>
透過 Steam 輸入支援：在 Steam 中對《隻狼》按右鍵 > 內容 > 控制器，將其啟用。目前只用 Xbox 控制器測試過。

**怎麼判斷是不是別的裝置造成的？**<br>
按 Win+R，輸入 `joy.cpl` 並按 Enter。如果清單裡除了你的控制器還有別的東西，《隻狼》可能正在讀取那個裝置。

## 意見回饋
有效還是無效？[建立一個 issue](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose)。

## 開發者
| | |
|---|---|
| `src/` | Mod 本體，只有一個 C 檔案。`src/build.bat` 會編譯並執行檢查。 |
| `repro/` | 測試用 DLL，在遊戲內模擬這兩個問題並記錄遊戲的行為。 |
| `tools/` | `readme.py` 產生這些 README。 |

## 支持
Mod 是免費的。如果它讓你玩到了遊戲，想表達感謝，可以[在 Ko-fi 請我喝杯咖啡](https://ko-fi.com/adriamartin)。謝謝！

<a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>粉絲作品，與 FromSoftware 和 Activision 無關，也未獲其認可。</sub>

<sub>隻狼 手把沒反應, 隻狼 手把不能用, 隻狼 偵測不到手把, 隻狼 控制器 PC, 隻狼 Xbox 手把, 隻狼 PS4 手把, 隻狼 PS5 手把</sub>
