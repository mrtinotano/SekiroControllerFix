<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="../docs/banner.jpg" width="860" alt="Corrige Sekiro: Shadows Die Twice não detectar nenhum controle no PC.">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>Corrige Sekiro: Shadows Die Twice não detectar nenhum controle no PC.</b><br>
  Um único arquivo, nada para configurar. Para os PCs em que nenhum controle funciona, seja qual for o que você conectar.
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
  <b>Português (Brasil)</b> ·
  <a href="../readme/README.ru.md">Русский</a> ·
  <a href="../readme/README.ja.md">日本語</a> ·
  <a href="../readme/README.ko.md">한국어</a> ·
  <a href="../readme/README.zh.md">简体中文</a> ·
  <a href="../readme/README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="https://github.com/mrtinotano/SekiroControllerFix/releases/latest"><b>Baixar o mod</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose">Conte se funcionou</a> ·
  <a href="https://ko-fi.com/adriamartin">Doar</a>
</p>

## É este o seu problema?
O Windows e outros jogos veem o seu controle, mas o Sekiro o ignora. Trocar de controle, reinstalar ou reconectar não muda nada, e o mesmo controle funciona no Sekiro em outro PC.

## Instalação
1. Baixe `SekiroControllerFix.zip` em [Releases](https://github.com/mrtinotano/SekiroControllerFix/releases/latest).
2. Extraia `xinput1_3.dll` na pasta onde está o `sekiro.exe` (Steam: clique direito em Sekiro > Gerenciar > Explorar arquivos locais).
3. Jogue.

Para remover, apague `xinput1_3.dll` dessa pasta. Nenhum arquivo do jogo é modificado. Ele não usa o nome `dinput8.dll`, então pode conviver com o Mod Engine.

## Por que acontece
O Sekiro lista os controles DirectInput e pergunta ao Windows (via WMI) quais são de Xbox, para ler esses via XInput. Duas coisas do PC quebram esse processo:

- **Outro dispositivo se registra como controle** (vJoy e outros controles virtuais, alguns teclados analógicos, entradas duplicadas). Se ele vier primeiro, o jogo o abre e ignora o seu controle de verdade.
- **A consulta WMI falha.** O jogo então abre o controle de Xbox via DirectInput e não responde a ele.

As duas dependem do PC, não do controle. Por isso trocá-lo não adianta.

## O que o mod faz
- Esconde do jogo todos os controles DirectInput, assim nenhum outro dispositivo toma o seu lugar e a consulta WMI não é necessária.
- Mostra ao jogo um único controle XInput sempre conectado, alimentado pelo que você estiver usando. Você pode ligá-lo, desconectá-lo ou trocar por outro enquanto joga.

## Testes
| Dentro do Sekiro 1.06 | O controle responde? |
|---|---|
| Nada simulado, sem o mod | ✅ Sim |
| Controle fantasma, sem o mod | ❌ Não |
| Consulta WMI quebrada, sem o mod | ❌ Não |
| Os dois problemas, com a correção | ✅ Sim |

Os problemas foram **simulados** em um único PC, com um controle de Xbox com fio e Steam Input. Se você tem o bug real, [o seu relato](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose) é muito bem-vindo, tenha funcionado ou não.

## Limitações conhecidas
- Controles de PlayStation, Switch e outros que não são de Xbox precisam do Steam Input ativado para o Sekiro.
- Não ajuda se o Windows ou a Steam também não veem o controle.
- Não pode ser combinado com outro mod que use o nome `xinput1_3.dll`.
- A DLL não é assinada, então um antivírus pode reclamar. O código está aqui e você mesmo pode compilá-la.

## Perguntas frequentes
**O Sekiro não detecta meu controle de Xbox. Este mod resolve?**<br>
Se o Windows e outros jogos veem o controle e só o Sekiro o ignora, é exatamente o caso para o qual este mod foi feito.

**Funciona com controles de PS4, PS5 (DualSense) ou Switch Pro?**<br>
Pelo Steam Input: na Steam, clique direito em Sekiro > Propriedades > Controle e ative. Por enquanto só foi testado com um controle de Xbox.

**Como sei se a culpa é de outro dispositivo?**<br>
Pressione Win+R, digite `joy.cpl` e aperte Enter. Se a lista mostrar algo além do seu controle, talvez o Sekiro esteja ouvindo esse dispositivo.

## Comentários
Funcionou ou não? [Abra uma issue](https://github.com/mrtinotano/SekiroControllerFix/issues/new/choose).

## Para desenvolvedores
| | |
|---|---|
| `src/` | O mod: um arquivo em C. `src/build.bat` o compila e roda as verificações. |
| `repro/` | Uma DLL de teste que simula os dois problemas dentro do jogo e registra o que ele faz. |
| `tools/` | `readme.py` escreve estes READMEs. |

## Apoio
O mod é grátis. Se ele permitiu que você jogasse e quiser agradecer o trabalho, pode [me pagar um café no Ko-fi](https://ko-fi.com/adriamartin). Obrigado!

<a href="https://ko-fi.com/adriamartin"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>Feito por fã, sem vínculo com a FromSoftware ou a Activision nem apoio delas.</sub>

<sub>Sekiro controle não funciona PC, Sekiro não detecta o controle, Sekiro não reconhece o controle, Sekiro controle Xbox, Sekiro controle PS4, Sekiro controle PS5</sub>
