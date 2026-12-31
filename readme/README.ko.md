<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="../docs/banner.jpg" width="860" alt="PC판 세키로(Sekiro: Shadows Die Twice)가 컨트롤러를 전혀 인식하지 못하는 문제를 고칩니다.">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>PC판 세키로(Sekiro: Shadows Die Twice)가 컨트롤러를 전혀 인식하지 못하는 문제를 고칩니다.</b><br>
  파일 하나면 되고 설정할 것이 없습니다. 어떤 컨트롤러를 연결해도 작동하지 않는 PC를 위한 모드입니다.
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
  <b>한국어</b> ·
  <a href="../readme/README.zh.md">简体中文</a> ·
  <a href="../readme/README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><b>모드 다운로드</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose">결과 알려주기</a> ·
  <a href="https://ko-fi.com/adriamartin">후원하기</a>
</p>

## 이런 문제인가요?
Windows와 다른 게임은 컨트롤러를 인식하는데 세키로만 무시합니다. 다른 컨트롤러로 바꾸거나 재설치하거나 다시 연결해도 그대로이고, 같은 컨트롤러가 다른 PC의 세키로에서는 작동합니다.

## 설치
1. [Releases](https://github.com/mrtinotano/SekiroControllerFix/releases/latest)에서 `SekiroControllerFix.zip`을 다운로드합니다.
2. `sekiro.exe`가 있는 폴더에 `xinput1_3.dll`을 풉니다(Steam: 세키로 우클릭 > 관리 > 로컬 파일 보기).
3. 게임을 실행합니다.

제거하려면 그 폴더에서 `xinput1_3.dll`을 삭제하세요. 게임 파일은 수정하지 않습니다. `dinput8.dll`이라는 이름을 쓰지 않으므로 Mod Engine과 함께 쓸 수 있습니다.

## 원인
세키로는 DirectInput 컨트롤러 목록을 만들고, 그중 어떤 것이 Xbox 컨트롤러인지 Windows에 (WMI로) 물어본 뒤 그것을 XInput으로 읽습니다. PC의 두 가지 문제가 이 과정을 망가뜨립니다.

- **다른 장치가 컨트롤러로 등록된 경우**(vJoy 같은 가상 컨트롤러, 일부 아날로그 키보드, 중복 항목). 그 장치가 먼저 나오면 게임은 그것을 열고 진짜 컨트롤러를 무시합니다.
- **WMI 조회가 실패하는 경우.** 게임이 Xbox 컨트롤러를 DirectInput으로 열어 버리고 반응하지 않습니다.

둘 다 컨트롤러가 아니라 PC에 달린 문제입니다. 그래서 컨트롤러를 바꿔도 소용이 없습니다.

## 모드가 하는 일
- 모든 DirectInput 컨트롤러를 게임에서 숨깁니다. 다른 장치가 자리를 차지할 수 없고 WMI 조회도 필요 없어집니다.
- 항상 연결된 XInput 컨트롤러 하나만 게임에 보여 주고, 실제로 사용 중인 컨트롤러의 입력을 전달합니다. 플레이 중에 켜거나 뽑거나 다른 것으로 바꿀 수 있습니다.

## 테스트
| 세키로 1.06 안에서 | 컨트롤러가 반응하나요? |
|---|---|
| 재현 없음, 모드 없음 | ✅ 예 |
| 가짜 컨트롤러, 모드 없음 | ❌ 아니요 |
| 고장 난 WMI 조회, 모드 없음 | ❌ 아니요 |
| 두 문제 모두, 수정 적용 | ✅ 예 |

문제는 PC 한 대에서 **재현한** 것이며, 유선 Xbox 컨트롤러와 Steam 입력을 사용했습니다. 실제로 이 버그를 겪고 있다면 해결 여부와 상관없이 [결과를 알려 주세요](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose).

## 알려진 제한
- PlayStation, Switch 등 Xbox가 아닌 컨트롤러는 세키로의 Steam 입력을 켜야 합니다.
- Windows나 Steam도 컨트롤러를 인식하지 못한다면 도움이 되지 않습니다.
- `xinput1_3.dll`이라는 이름을 쓰는 다른 모드와 함께 쓸 수 없습니다.
- DLL에 서명이 없어 백신이 경고할 수 있습니다. 소스가 여기 있으니 직접 빌드할 수 있습니다.

## 자주 묻는 질문
**세키로가 Xbox 컨트롤러를 인식하지 못합니다. 이걸로 해결되나요?**<br>
Windows와 다른 게임은 컨트롤러를 인식하는데 세키로만 무시한다면, 바로 그런 경우를 위해 만든 모드입니다.

**PS4, PS5(DualSense), Switch Pro 컨트롤러도 되나요?**<br>
Steam 입력을 통해 됩니다. Steam에서 세키로 우클릭 > 속성 > 컨트롤러에서 켜세요. 지금까지는 Xbox 컨트롤러로만 테스트했습니다.

**다른 장치가 원인인지 어떻게 알 수 있나요?**<br>
Win+R을 누르고 `joy.cpl`을 입력한 뒤 Enter를 누르세요. 목록에 내 컨트롤러 말고 다른 것이 있다면 세키로가 그 장치를 보고 있을 수 있습니다.

## 피드백
해결되었나요, 아닌가요? [이슈를 남겨 주세요](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose).

## 개발자용
| | |
|---|---|
| `src/` | 모드 본체. C 파일 하나입니다. `src/build.bat`이 빌드하고 검사를 실행합니다. |
| `repro/` | 두 문제를 게임 안에서 재현하고 게임의 동작을 기록하는 테스트용 DLL. |
| `tools/` | `readme.py`가 이 README들을 작성합니다. |

## 후원
모드는 무료입니다. 덕분에 게임을 할 수 있게 되어 고마움을 전하고 싶다면 [Ko-fi에서 커피 한 잔](https://ko-fi.com/adriamartin)을 사 주세요. 감사합니다!

<a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>팬이 만든 모드이며 FromSoftware 및 Activision과 관련이 없고 승인을 받지 않았습니다.</sub>

<sub>세키로 컨트롤러 인식 안됨, 세키로 패드 인식 안됨, 세키로 컨트롤러 안됨 PC, 세키로 엑박 패드, 세키로 PS4 패드, 세키로 듀얼센스</sub>
