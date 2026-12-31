<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="../docs/banner.jpg" width="860" alt="PC版『SEKIRO: SHADOWS DIE TWICE』がコントローラーをまったく認識しない不具合を修正します。">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>PC版『SEKIRO: SHADOWS DIE TWICE』がコントローラーをまったく認識しない不具合を修正します。</b><br>
  ファイルは1つだけ、設定は不要です。どのコントローラーをつないでも動かないPCのためのModです。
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
  <b>日本語</b> ·
  <a href="../readme/README.ko.md">한국어</a> ·
  <a href="../readme/README.zh.md">简体中文</a> ·
  <a href="../readme/README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><b>Modをダウンロード</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose">結果を報告する</a> ·
  <a href="https://ko-fi.com/adriamartin">寄付する</a>
</p>

## こんな症状ですか？
Windowsや他のゲームではコントローラーが認識されるのに、SEKIROだけが反応しない。別のコントローラーに替えても、再インストールしても、つなぎ直しても変わらず、同じコントローラーが別のPCのSEKIROでは動く。

## インストール
1. [Releases](https://github.com/mrtinotano/SekiroControllerFix/releases/latest)から`SekiroControllerFix.zip`をダウンロードします。
2. `xinput1_3.dll`を`sekiro.exe`のあるフォルダーに展開します（Steam：SEKIROを右クリック > 管理 > ローカルファイルを閲覧）。
3. ゲームを起動します。

削除するには、そのフォルダーの`xinput1_3.dll`を消してください。ゲームのファイルは変更しません。`dinput8.dll`という名前は使わないため、Mod Engineと共存できます。

## 原因
SEKIROはDirectInputのコントローラーを列挙し、どれがXbox用かをWindowsに（WMIで）問い合わせ、それらをXInputで読み取ります。PC側の次の2つがこの流れを壊します。

- **別のデバイスがコントローラーとして登録されている**（vJoyなどの仮想コントローラー、一部のアナログキーボード、重複した項目）。それが先頭に来ると、ゲームはそちらを開き、本物のコントローラーを無視します。
- **WMIの問い合わせが失敗する。** ゲームはXboxコントローラーをDirectInputで開いてしまい、操作に反応しません。

どちらもコントローラーではなくPC側の問題です。そのため、コントローラーを替えても直りません。

## Modの動作
- DirectInputのコントローラーをすべてゲームから隠します。他のデバイスに場所を取られることがなくなり、WMIの問い合わせも不要になります。
- 常に接続されたXInputコントローラーを1台だけゲームに見せ、実際に使っているコントローラーの入力を渡します。プレイ中に電源を入れたり、抜いたり、別のものに替えたりできます。

## テスト結果
| SEKIRO 1.06内 | コントローラーは反応するか |
|---|---|
| 再現なし、Modなし | ✅ はい |
| 偽のコントローラー、Modなし | ❌ いいえ |
| WMIの故障、Modなし | ❌ いいえ |
| 両方の問題、修正あり | ✅ はい |

問題は1台のPCで**再現した**もので、有線のXboxコントローラーとSteam入力を使いました。実際に不具合が起きている方は、直っても直らなくても[結果をお知らせください](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose)。

## 既知の制限
- PlayStation、SwitchなどXbox以外のコントローラーでは、SEKIROのSteam入力を有効にする必要があります。
- WindowsやSteamもコントローラーを認識していない場合は効果がありません。
- `xinput1_3.dll`という名前を使う他のModとは併用できません。
- DLLは署名されていないため、ウイルス対策ソフトが警告する場合があります。ソースはここにあり、自分でビルドできます。

## よくある質問
**SEKIROがXboxコントローラーを認識しません。これで直りますか？**<br>
Windowsや他のゲームでは認識され、SEKIROだけが反応しない場合は、まさにこのModの対象です。

**PS4、PS5（DualSense）、Switch Proコントローラーでも使えますか？**<br>
Steam入力を使います。SteamでSEKIROを右クリック > プロパティ > コントローラーから有効にしてください。今のところXboxコントローラーでのみテストしています。

**別のデバイスが原因かどうかは、どうすればわかりますか？**<br>
Win+Rを押し、`joy.cpl`と入力してEnterを押します。使っているコントローラー以外のものが表示されたら、SEKIROがそのデバイスを見ている可能性があります。

## フィードバック
直りましたか？ 直りませんでしたか？ [Issueを作成](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose)してください。

## 開発者向け
| | |
|---|---|
| `src/` | Mod本体。Cのファイル1つです。`src/build.bat`でビルドとチェックを行います。 |
| `repro/` | 2つの問題をゲーム内で再現し、ゲームの動作を記録するテスト用DLL。 |
| `tools/` | `readme.py`がこれらのREADMEを書き出します。 |

## 支援
Modは無料です。おかげで遊べた、お礼がしたいという方は、[Ko-fiでコーヒーをおごって](https://ko-fi.com/adriamartin)いただけるとうれしいです。ありがとうございます！

<a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>ファンによる制作物で、フロム・ソフトウェアおよびActivisionとは関係なく、承認も受けていません。</sub>

<sub>SEKIRO コントローラー 認識しない, SEKIRO コントローラー 反応しない PC, 隻狼 コントローラー 効かない, SEKIRO PC パッド, SEKIRO PS4コントローラー, SEKIRO DualSense</sub>
