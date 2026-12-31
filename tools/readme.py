"""Writes README.md and readme/README.<lang>.md. Run from anywhere: python tools/readme.py"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = "https://github.com/mrtinotano/SekiroControllerFix"
SITE = "https://mrtinotano.github.io/SekiroControllerFix/"
KOFI = "https://ko-fi.com/adriamartin"
NAMES = {"en": "English", "es": "Español", "fr": "Français", "de": "Deutsch", "it": "Italiano", "pt": "Português (Brasil)",
         "ru": "Русский", "ja": "日本語", "ko": "한국어", "zh": "简体中文", "zh-TW": "繁體中文"}

# tag, sub, download, report, donate | h_sym, sym | h_inst, inst(3), remove | h_why, why, why1, why2, why3
# h_does, does1, does2 | h_test, test head(2), rows(4), yes, no, test_note | h_lim, lim(4) | h_fb, fb | h_dev, dev(3) | h_sup, sup
T = {
"en": dict(
 tag="Fixes Sekiro: Shadows Die Twice not detecting any controller on PC.",
 sub="One file, nothing to configure. For the PCs where no controller ever works, whichever one you plug in.",
 dl="Download the mod", rep="Tell me if it worked", don="Donate",
 h_sym="Is this your problem?", sym="Windows and other games see your controller, but Sekiro ignores it. Another controller, reinstalling or reconnecting changes nothing, and the same controller works in Sekiro on another PC.",
 h_inst="Install", inst=["Download `SekiroControllerFix.zip` from [Releases]({url}/releases/latest).", "Extract `xinput1_3.dll` into the folder where `sekiro.exe` is (Steam: right-click Sekiro > Manage > Browse local files).", "Play."],
 rem="To remove it, delete `xinput1_3.dll` from that folder. No game file is modified. It does not use the `dinput8.dll` name, so it can sit next to Mod Engine.",
 h_why="Why it happens", why="Sekiro lists the DirectInput controllers and asks Windows (through WMI) which of them are Xbox controllers, to read those through XInput. Two things in the PC break that:",
 why1="**Another device registers as a controller** (vJoy and other virtual controllers, some analog keyboards, duplicated entries). If it comes first, the game opens it and ignores your real controller.",
 why2="**The WMI query fails.** The game then opens the Xbox controller through DirectInput and does not respond to it.",
 why3="Both depend on the PC, not on the controller. That is why changing it does not help.",
 h_does="What the mod does", does1="Hides every DirectInput controller from the game, so no other device can take your place and the WMI query is not needed.",
 does2="Shows the game one XInput controller that is always connected, and feeds it from the one you are using. You can turn it on, unplug it or switch to another while playing.",
 h_test="Tested", th=["Inside Sekiro 1.06", "Does the controller respond?"], rows=["Nothing simulated, without the mod", "Phantom controller, without the mod", "Broken WMI query, without the mod", "Both problems, with the fix"], yes="Yes", no="No",
 note="The problems were **simulated** on one PC, with a wired Xbox controller and Steam Input. If you have the real bug, [your report]({url}/issues/new/choose) is very welcome, whether it worked or not.",
 h_lim="Known limitations", lim=["PlayStation, Switch and other non-Xbox controllers need Steam Input enabled for Sekiro.", "It cannot help if Windows or Steam do not see the controller either.", "It cannot be combined with another mod that uses the `xinput1_3.dll` name.", "The DLL is not signed, so an antivirus may complain. The source is here and you can build it yourself."],
 h_fb="Feedback", fb="Did it work, or not? [Open an issue]({url}/issues/new/choose).",
 h_dev="For developers", dev=["The mod: one C file. `src/build.bat` builds it and runs its checks.", "A test DLL that simulates both problems inside the game and logs what the game does.", "`readme.py` writes these READMEs."],
 h_sup="Support", sup="The mod is free. If it let you play and you want to thank the work, you can [buy me a coffee on Ko-fi]({kofi}). Thank you!",
 fan="Fan-made, not affiliated with or endorsed by FromSoftware or Activision."),
"es": dict(
 tag="Arregla que Sekiro: Shadows Die Twice no detecte ningún mando en PC.",
 sub="Un solo archivo, sin nada que configurar. Para los PC en los que nunca funciona ningún mando, conectes el que conectes.",
 dl="Descargar el mod", rep="Cuéntame si te ha funcionado", don="Donar",
 h_sym="¿Es este tu problema?", sym="Windows y otros juegos ven tu mando, pero Sekiro lo ignora. Cambiar de mando, reinstalar o reconectar no sirve de nada, y ese mismo mando funciona en Sekiro en otro PC.",
 h_inst="Instalar", inst=["Descarga `SekiroControllerFix.zip` desde [Releases]({url}/releases/latest).", "Extrae `xinput1_3.dll` en la carpeta donde está `sekiro.exe` (Steam: clic derecho en Sekiro > Administrar > Ver archivos locales).", "Juega."],
 rem="Para quitarlo, borra `xinput1_3.dll` de esa carpeta. No modifica ningún archivo del juego. No usa el nombre `dinput8.dll`, así que puede convivir con Mod Engine.",
 h_why="Por qué ocurre", why="Sekiro lista los mandos DirectInput y pregunta a Windows (por WMI) cuáles son de Xbox, para leer esos por XInput. Hay dos cosas del PC que rompen ese proceso:",
 why1="**Otro dispositivo se registra como mando** (vJoy y otros mandos virtuales, algunos teclados analógicos, entradas duplicadas). Si sale el primero, el juego lo abre e ignora tu mando real.",
 why2="**La consulta WMI falla.** El juego abre entonces el mando de Xbox por DirectInput y no le hace caso.",
 why3="Las dos dependen del PC, no del mando. Por eso cambiarlo no sirve.",
 h_does="Qué hace el mod", does1="Oculta al juego todos los mandos DirectInput, así ningún otro dispositivo puede ocupar tu puesto y la consulta WMI no hace falta.",
 does2="Le muestra al juego un único mando XInput siempre conectado y lo alimenta con el que estés usando. Puedes encenderlo, desenchufarlo o cambiar a otro mientras juegas.",
 h_test="Pruebas", th=["Dentro de Sekiro 1.06", "¿Responde el mando?"], rows=["Nada simulado, sin el mod", "Mando fantasma, sin el mod", "Consulta WMI rota, sin el mod", "Los dos problemas, con el arreglo"], yes="Sí", no="No",
 note="Los problemas se **simularon** en un solo PC, con un mando de Xbox por cable y Steam Input. Si sufres el bug real, [tu experiencia]({url}/issues/new/choose) ayuda mucho, te haya funcionado o no.",
 h_lim="Limitaciones conocidas", lim=["Los mandos de PlayStation, Switch y otros que no son de Xbox necesitan Steam Input activado para Sekiro.", "No sirve si Windows o Steam tampoco ven el mando.", "No se puede combinar con otro mod que use el nombre `xinput1_3.dll`.", "La DLL no está firmada, así que un antivirus puede quejarse. El código está aquí y puedes compilarla tú."],
 h_fb="Opiniones", fb="¿Te ha funcionado o no? [Abre un issue]({url}/issues/new/choose).",
 h_dev="Para desarrolladores", dev=["El mod: un archivo en C. `src/build.bat` lo compila y ejecuta sus comprobaciones.", "Una DLL de prueba que simula los dos problemas dentro del juego y registra lo que hace.", "`readme.py` escribe estos README."],
 h_sup="Apoyo", sup="El mod es gratis. Si te ha permitido jugar y quieres agradecer el trabajo, puedes [invitarme a un café en Ko-fi]({kofi}). ¡Gracias!",
 fan="Hecho por un fan, sin relación con FromSoftware ni Activision ni respaldo suyo."),
"fr": dict(
 tag="Corrige Sekiro: Shadows Die Twice qui ne détecte aucune manette sur PC.",
 sub="Un seul fichier, rien à configurer. Pour les PC où aucune manette ne fonctionne jamais, quelle que soit celle que vous branchez.",
 dl="Télécharger le mod", rep="Dites-moi si ça a marché", don="Faire un don",
 h_sym="Est-ce votre problème ?", sym="Windows et les autres jeux voient votre manette, mais Sekiro l'ignore. Changer de manette, réinstaller ou rebrancher ne change rien, et la même manette fonctionne dans Sekiro sur un autre PC.",
 h_inst="Installation", inst=["Téléchargez `SekiroControllerFix.zip` depuis [Releases]({url}/releases/latest).", "Extrayez `xinput1_3.dll` dans le dossier où se trouve `sekiro.exe` (Steam : clic droit sur Sekiro > Gérer > Parcourir les fichiers locaux).", "Jouez."],
 rem="Pour le retirer, supprimez `xinput1_3.dll` de ce dossier. Aucun fichier du jeu n'est modifié. Il n'utilise pas le nom `dinput8.dll` et peut donc cohabiter avec Mod Engine.",
 h_why="Pourquoi cela arrive", why="Sekiro liste les manettes DirectInput et demande à Windows (via WMI) lesquelles sont des manettes Xbox, pour lire celles-ci via XInput. Deux choses propres au PC cassent ce processus :",
 why1="**Un autre périphérique se déclare comme manette** (vJoy et autres manettes virtuelles, certains claviers analogiques, entrées en double). S'il arrive en premier, le jeu l'ouvre et ignore votre vraie manette.",
 why2="**La requête WMI échoue.** Le jeu ouvre alors la manette Xbox via DirectInput et n'y réagit pas.",
 why3="Les deux dépendent du PC, pas de la manette. C'est pourquoi en changer ne sert à rien.",
 h_does="Ce que fait le mod", does1="Il cache au jeu toutes les manettes DirectInput : aucun autre périphérique ne peut prendre votre place et la requête WMI devient inutile.",
 does2="Il présente au jeu une seule manette XInput toujours connectée, alimentée par celle que vous utilisez. Vous pouvez l'allumer, la débrancher ou en changer en pleine partie.",
 h_test="Tests", th=["Dans Sekiro 1.06", "La manette répond-elle ?"], rows=["Rien de simulé, sans le mod", "Manette fantôme, sans le mod", "Requête WMI cassée, sans le mod", "Les deux problèmes, avec le correctif"], yes="Oui", no="Non",
 note="Les problèmes ont été **simulés** sur un seul PC, avec une manette Xbox filaire et Steam Input. Si vous avez le vrai bug, [votre retour]({url}/issues/new/choose) est le bienvenu, que ça ait marché ou non.",
 h_lim="Limites connues", lim=["Les manettes PlayStation, Switch et autres que Xbox nécessitent Steam Input activé pour Sekiro.", "Il ne peut rien faire si Windows ou Steam ne voient pas non plus la manette.", "Il ne peut pas être combiné avec un autre mod utilisant le nom `xinput1_3.dll`.", "La DLL n'est pas signée, un antivirus peut donc réagir. Le code source est ici et vous pouvez la compiler vous-même."],
 h_fb="Retours", fb="Ça a marché, ou pas ? [Ouvrez une issue]({url}/issues/new/choose).",
 h_dev="Pour les développeurs", dev=["Le mod : un seul fichier C. `src/build.bat` le compile et lance ses vérifications.", "Une DLL de test qui simule les deux problèmes dans le jeu et note ce qu'il fait.", "`readme.py` écrit ces README."],
 h_sup="Soutien", sup="Le mod est gratuit. S'il vous a permis de jouer et que vous voulez remercier ce travail, vous pouvez [m'offrir un café sur Ko-fi]({kofi}). Merci !",
 fan="Créé par un fan, sans lien avec FromSoftware ni Activision, ni approbation de leur part."),
"de": dict(
 tag="Behebt, dass Sekiro: Shadows Die Twice auf dem PC keinen Controller erkennt.",
 sub="Eine einzige Datei, nichts einzustellen. Für PCs, auf denen nie ein Controller funktioniert, egal welchen man anschließt.",
 dl="Mod herunterladen", rep="Sag mir, ob es geklappt hat", don="Spenden",
 h_sym="Ist das dein Problem?", sym="Windows und andere Spiele sehen deinen Controller, aber Sekiro ignoriert ihn. Ein anderer Controller, Neuinstallieren oder Neuverbinden ändert nichts, und derselbe Controller funktioniert in Sekiro auf einem anderen PC.",
 h_inst="Installation", inst=["Lade `SekiroControllerFix.zip` unter [Releases]({url}/releases/latest) herunter.", "Entpacke `xinput1_3.dll` in den Ordner, in dem `sekiro.exe` liegt (Steam: Rechtsklick auf Sekiro > Verwalten > Lokale Dateien durchsuchen).", "Spielen."],
 rem="Zum Entfernen löschst du `xinput1_3.dll` aus diesem Ordner. Keine Spieldatei wird verändert. Der Name `dinput8.dll` wird nicht verwendet, daher verträgt es sich mit Mod Engine.",
 h_why="Warum das passiert", why="Sekiro listet die DirectInput-Controller auf und fragt Windows (über WMI), welche davon Xbox-Controller sind, um diese über XInput zu lesen. Zwei Dinge am PC stören das:",
 why1="**Ein anderes Gerät meldet sich als Controller** (vJoy und andere virtuelle Controller, manche analoge Tastaturen, doppelte Einträge). Steht es an erster Stelle, öffnet das Spiel es und ignoriert deinen echten Controller.",
 why2="**Die WMI-Abfrage schlägt fehl.** Das Spiel öffnet den Xbox-Controller dann über DirectInput und reagiert nicht auf ihn.",
 why3="Beides hängt vom PC ab, nicht vom Controller. Deshalb hilft es nicht, ihn zu wechseln.",
 h_does="Was der Mod macht", does1="Er versteckt alle DirectInput-Controller vor dem Spiel. So kann kein anderes Gerät deinen Platz einnehmen, und die WMI-Abfrage wird nicht gebraucht.",
 does2="Er zeigt dem Spiel einen einzigen, immer verbundenen XInput-Controller und speist ihn mit dem, den du gerade benutzt. Du kannst ihn während des Spielens einschalten, abziehen oder wechseln.",
 h_test="Getestet", th=["In Sekiro 1.06", "Reagiert der Controller?"], rows=["Nichts simuliert, ohne Mod", "Phantom-Controller, ohne Mod", "Defekte WMI-Abfrage, ohne Mod", "Beide Probleme, mit dem Fix"], yes="Ja", no="Nein",
 note="Die Probleme wurden auf einem einzigen PC **simuliert**, mit kabelgebundenem Xbox-Controller und Steam Input. Wenn du den echten Fehler hast, ist [dein Bericht]({url}/issues/new/choose) sehr willkommen, ob es geklappt hat oder nicht.",
 h_lim="Bekannte Einschränkungen", lim=["PlayStation-, Switch- und andere Nicht-Xbox-Controller brauchen aktiviertes Steam Input für Sekiro.", "Er hilft nicht, wenn auch Windows oder Steam den Controller nicht sehen.", "Er lässt sich nicht mit einem anderen Mod kombinieren, der den Namen `xinput1_3.dll` benutzt.", "Die DLL ist nicht signiert, ein Virenscanner könnte sich also melden. Der Quellcode liegt hier, du kannst sie selbst bauen."],
 h_fb="Rückmeldung", fb="Hat es geklappt oder nicht? [Öffne ein Issue]({url}/issues/new/choose).",
 h_dev="Für Entwickler", dev=["Der Mod: eine C-Datei. `src/build.bat` baut ihn und führt seine Prüfungen aus.", "Eine Test-DLL, die beide Probleme im Spiel simuliert und protokolliert, was das Spiel tut.", "`readme.py` schreibt diese READMEs."],
 h_sup="Unterstützung", sup="Der Mod ist kostenlos. Wenn du dank ihm spielen kannst und dich bedanken möchtest, kannst du mir [auf Ko-fi einen Kaffee spendieren]({kofi}). Danke!",
 fan="Von einem Fan gemacht, ohne Verbindung zu oder Unterstützung durch FromSoftware oder Activision."),
"it": dict(
 tag="Risolve Sekiro: Shadows Die Twice che non rileva nessun controller su PC.",
 sub="Un solo file, niente da configurare. Per i PC in cui nessun controller funziona mai, qualunque sia quello collegato.",
 dl="Scarica la mod", rep="Dimmi se ha funzionato", don="Dona",
 h_sym="È questo il tuo problema?", sym="Windows e gli altri giochi vedono il controller, ma Sekiro lo ignora. Cambiare controller, reinstallare o ricollegarlo non cambia nulla, e lo stesso controller funziona in Sekiro su un altro PC.",
 h_inst="Installazione", inst=["Scarica `SekiroControllerFix.zip` da [Releases]({url}/releases/latest).", "Estrai `xinput1_3.dll` nella cartella dove si trova `sekiro.exe` (Steam: clic destro su Sekiro > Gestisci > Sfoglia i file locali).", "Gioca."],
 rem="Per rimuoverla, elimina `xinput1_3.dll` da quella cartella. Nessun file del gioco viene modificato. Non usa il nome `dinput8.dll`, quindi può convivere con Mod Engine.",
 h_why="Perché succede", why="Sekiro elenca i controller DirectInput e chiede a Windows (tramite WMI) quali sono controller Xbox, per leggere quelli tramite XInput. Due cose del PC rompono questo processo:",
 why1="**Un altro dispositivo si registra come controller** (vJoy e altri controller virtuali, alcune tastiere analogiche, voci duplicate). Se viene per primo, il gioco lo apre e ignora il tuo vero controller.",
 why2="**La richiesta WMI fallisce.** Il gioco apre allora il controller Xbox tramite DirectInput e non risponde.",
 why3="Entrambe dipendono dal PC, non dal controller. Per questo cambiarlo non serve.",
 h_does="Cosa fa la mod", does1="Nasconde al gioco tutti i controller DirectInput, così nessun altro dispositivo può prendere il tuo posto e la richiesta WMI non serve.",
 does2="Mostra al gioco un unico controller XInput sempre collegato e lo alimenta con quello che stai usando. Puoi accenderlo, scollegarlo o cambiarlo mentre giochi.",
 h_test="Test", th=["Dentro Sekiro 1.06", "Il controller risponde?"], rows=["Niente di simulato, senza la mod", "Controller fantasma, senza la mod", "Richiesta WMI guasta, senza la mod", "Entrambi i problemi, con la correzione"], yes="Sì", no="No",
 note="I problemi sono stati **simulati** su un solo PC, con un controller Xbox via cavo e Steam Input. Se hai il bug reale, [la tua esperienza]({url}/issues/new/choose) è molto gradita, che abbia funzionato o no.",
 h_lim="Limiti noti", lim=["I controller PlayStation, Switch e gli altri non Xbox richiedono Steam Input attivato per Sekiro.", "Non può aiutare se nemmeno Windows o Steam vedono il controller.", "Non si può combinare con un'altra mod che usa il nome `xinput1_3.dll`.", "La DLL non è firmata, quindi un antivirus potrebbe segnalarla. Il codice è qui e puoi compilarla da te."],
 h_fb="Riscontri", fb="Ha funzionato o no? [Apri una issue]({url}/issues/new/choose).",
 h_dev="Per gli sviluppatori", dev=["La mod: un solo file C. `src/build.bat` la compila ed esegue i suoi controlli.", "Una DLL di prova che simula i due problemi dentro il gioco e registra cosa fa.", "`readme.py` scrive questi README."],
 h_sup="Sostegno", sup="La mod è gratuita. Se ti ha permesso di giocare e vuoi ringraziare per il lavoro, puoi [offrirmi un caffè su Ko-fi]({kofi}). Grazie!",
 fan="Creata da un fan, non affiliata a FromSoftware o Activision né approvata da loro."),
"pt": dict(
 tag="Corrige Sekiro: Shadows Die Twice não detectar nenhum controle no PC.",
 sub="Um único arquivo, nada para configurar. Para os PCs em que nenhum controle funciona, seja qual for o que você conectar.",
 dl="Baixar o mod", rep="Conte se funcionou", don="Doar",
 h_sym="É este o seu problema?", sym="O Windows e outros jogos veem o seu controle, mas o Sekiro o ignora. Trocar de controle, reinstalar ou reconectar não muda nada, e o mesmo controle funciona no Sekiro em outro PC.",
 h_inst="Instalação", inst=["Baixe `SekiroControllerFix.zip` em [Releases]({url}/releases/latest).", "Extraia `xinput1_3.dll` na pasta onde está o `sekiro.exe` (Steam: clique direito em Sekiro > Gerenciar > Explorar arquivos locais).", "Jogue."],
 rem="Para remover, apague `xinput1_3.dll` dessa pasta. Nenhum arquivo do jogo é modificado. Ele não usa o nome `dinput8.dll`, então pode conviver com o Mod Engine.",
 h_why="Por que acontece", why="O Sekiro lista os controles DirectInput e pergunta ao Windows (via WMI) quais são de Xbox, para ler esses via XInput. Duas coisas do PC quebram esse processo:",
 why1="**Outro dispositivo se registra como controle** (vJoy e outros controles virtuais, alguns teclados analógicos, entradas duplicadas). Se ele vier primeiro, o jogo o abre e ignora o seu controle de verdade.",
 why2="**A consulta WMI falha.** O jogo então abre o controle de Xbox via DirectInput e não responde a ele.",
 why3="As duas dependem do PC, não do controle. Por isso trocá-lo não adianta.",
 h_does="O que o mod faz", does1="Esconde do jogo todos os controles DirectInput, assim nenhum outro dispositivo toma o seu lugar e a consulta WMI não é necessária.",
 does2="Mostra ao jogo um único controle XInput sempre conectado, alimentado pelo que você estiver usando. Você pode ligá-lo, desconectá-lo ou trocar por outro enquanto joga.",
 h_test="Testes", th=["Dentro do Sekiro 1.06", "O controle responde?"], rows=["Nada simulado, sem o mod", "Controle fantasma, sem o mod", "Consulta WMI quebrada, sem o mod", "Os dois problemas, com a correção"], yes="Sim", no="Não",
 note="Os problemas foram **simulados** em um único PC, com um controle de Xbox com fio e Steam Input. Se você tem o bug real, [o seu relato]({url}/issues/new/choose) é muito bem-vindo, tenha funcionado ou não.",
 h_lim="Limitações conhecidas", lim=["Controles de PlayStation, Switch e outros que não são de Xbox precisam do Steam Input ativado para o Sekiro.", "Não ajuda se o Windows ou a Steam também não veem o controle.", "Não pode ser combinado com outro mod que use o nome `xinput1_3.dll`.", "A DLL não é assinada, então um antivírus pode reclamar. O código está aqui e você mesmo pode compilá-la."],
 h_fb="Comentários", fb="Funcionou ou não? [Abra uma issue]({url}/issues/new/choose).",
 h_dev="Para desenvolvedores", dev=["O mod: um arquivo em C. `src/build.bat` o compila e roda as verificações.", "Uma DLL de teste que simula os dois problemas dentro do jogo e registra o que ele faz.", "`readme.py` escreve estes READMEs."],
 h_sup="Apoio", sup="O mod é grátis. Se ele permitiu que você jogasse e quiser agradecer o trabalho, pode [me pagar um café no Ko-fi]({kofi}). Obrigado!",
 fan="Feito por fã, sem vínculo com a FromSoftware ou a Activision nem apoio delas."),
"ru": dict(
 tag="Исправляет ошибку, из-за которой Sekiro: Shadows Die Twice на ПК не видит ни один геймпад.",
 sub="Один файл, настраивать ничего не нужно. Для компьютеров, на которых не работает никакой геймпад, какой ни подключи.",
 dl="Скачать мод", rep="Расскажите, помогло ли", don="Поддержать",
 h_sym="Это ваша проблема?", sym="Windows и другие игры видят геймпад, а Sekiro его игнорирует. Другой геймпад, переустановка или переподключение ничего не меняют, а на другом ПК этот же геймпад в Sekiro работает.",
 h_inst="Установка", inst=["Скачайте `SekiroControllerFix.zip` в разделе [Releases]({url}/releases/latest).", "Распакуйте `xinput1_3.dll` в папку, где лежит `sekiro.exe` (Steam: правый клик по Sekiro > Управление > Просмотреть локальные файлы).", "Играйте."],
 rem="Чтобы удалить мод, удалите `xinput1_3.dll` из этой папки. Файлы игры не изменяются. Имя `dinput8.dll` не используется, поэтому мод уживается с Mod Engine.",
 h_why="Почему это происходит", why="Sekiro получает список геймпадов DirectInput и спрашивает у Windows (через WMI), какие из них от Xbox, чтобы читать их через XInput. На некоторых ПК этому мешают две вещи:",
 why1="**Другое устройство выдаёт себя за геймпад** (vJoy и другие виртуальные геймпады, некоторые аналоговые клавиатуры, дублирующиеся записи). Если оно идёт первым, игра открывает его и игнорирует настоящий геймпад.",
 why2="**Запрос WMI завершается ошибкой.** Тогда игра открывает геймпад Xbox через DirectInput и не реагирует на него.",
 why3="Обе причины связаны с ПК, а не с геймпадом. Поэтому его замена не помогает.",
 h_does="Что делает мод", does1="Скрывает от игры все геймпады DirectInput: другое устройство не займёт ваше место, а запрос WMI становится не нужен.",
 does2="Показывает игре один всегда подключённый геймпад XInput и передаёт в него данные того, которым вы пользуетесь. Его можно включать, отключать и менять прямо во время игры.",
 h_test="Проверка", th=["В Sekiro 1.06", "Геймпад реагирует?"], rows=["Без имитации, без мода", "Фантомный геймпад, без мода", "Сломанный запрос WMI, без мода", "Обе проблемы, с исправлением"], yes="Да", no="Нет",
 note="Проблемы были **сымитированы** на одном ПК, с проводным геймпадом Xbox и Steam Input. Если у вас настоящая ошибка, [напишите о результате]({url}/issues/new/choose), помогло или нет.",
 h_lim="Известные ограничения", lim=["Для геймпадов PlayStation, Switch и других, кроме Xbox, нужно включить Steam Input для Sekiro.", "Мод не поможет, если геймпад не видят и Windows или Steam.", "Его нельзя совместить с другим модом, использующим имя `xinput1_3.dll`.", "DLL не подписана, поэтому антивирус может ругаться. Исходный код здесь, её можно собрать самостоятельно."],
 h_fb="Отзывы", fb="Помогло или нет? [Создайте issue]({url}/issues/new/choose).",
 h_dev="Для разработчиков", dev=["Мод: один файл на C. `src/build.bat` собирает его и запускает проверки.", "Тестовая DLL, которая имитирует обе проблемы в игре и записывает её действия.", "`readme.py` создаёт эти README."],
 h_sup="Поддержка", sup="Мод бесплатный. Если он помог вам поиграть и вы хотите поблагодарить за работу, можно [угостить меня кофе на Ko-fi]({kofi}). Спасибо!",
 fan="Фанатский проект, не связан с FromSoftware и Activision и не одобрен ими."),
"ja": dict(
 tag="PC版『SEKIRO: SHADOWS DIE TWICE』がコントローラーをまったく認識しない不具合を修正します。",
 sub="ファイルは1つだけ、設定は不要です。どのコントローラーをつないでも動かないPCのためのModです。",
 dl="Modをダウンロード", rep="結果を報告する", don="寄付する",
 h_sym="こんな症状ですか？", sym="Windowsや他のゲームではコントローラーが認識されるのに、SEKIROだけが反応しない。別のコントローラーに替えても、再インストールしても、つなぎ直しても変わらず、同じコントローラーが別のPCのSEKIROでは動く。",
 h_inst="インストール", inst=["[Releases]({url}/releases/latest)から`SekiroControllerFix.zip`をダウンロードします。", "`xinput1_3.dll`を`sekiro.exe`のあるフォルダーに展開します（Steam：SEKIROを右クリック > 管理 > ローカルファイルを閲覧）。", "ゲームを起動します。"],
 rem="削除するには、そのフォルダーの`xinput1_3.dll`を消してください。ゲームのファイルは変更しません。`dinput8.dll`という名前は使わないため、Mod Engineと共存できます。",
 h_why="原因", why="SEKIROはDirectInputのコントローラーを列挙し、どれがXbox用かをWindowsに（WMIで）問い合わせ、それらをXInputで読み取ります。PC側の次の2つがこの流れを壊します。",
 why1="**別のデバイスがコントローラーとして登録されている**（vJoyなどの仮想コントローラー、一部のアナログキーボード、重複した項目）。それが先頭に来ると、ゲームはそちらを開き、本物のコントローラーを無視します。",
 why2="**WMIの問い合わせが失敗する。** ゲームはXboxコントローラーをDirectInputで開いてしまい、操作に反応しません。",
 why3="どちらもコントローラーではなくPC側の問題です。そのため、コントローラーを替えても直りません。",
 h_does="Modの動作", does1="DirectInputのコントローラーをすべてゲームから隠します。他のデバイスに場所を取られることがなくなり、WMIの問い合わせも不要になります。",
 does2="常に接続されたXInputコントローラーを1台だけゲームに見せ、実際に使っているコントローラーの入力を渡します。プレイ中に電源を入れたり、抜いたり、別のものに替えたりできます。",
 h_test="テスト結果", th=["SEKIRO 1.06内", "コントローラーは反応するか"], rows=["再現なし、Modなし", "偽のコントローラー、Modなし", "WMIの故障、Modなし", "両方の問題、修正あり"], yes="はい", no="いいえ",
 note="問題は1台のPCで**再現した**もので、有線のXboxコントローラーとSteam入力を使いました。実際に不具合が起きている方は、直っても直らなくても[結果をお知らせください]({url}/issues/new/choose)。",
 h_lim="既知の制限", lim=["PlayStation、SwitchなどXbox以外のコントローラーでは、SEKIROのSteam入力を有効にする必要があります。", "WindowsやSteamもコントローラーを認識していない場合は効果がありません。", "`xinput1_3.dll`という名前を使う他のModとは併用できません。", "DLLは署名されていないため、ウイルス対策ソフトが警告する場合があります。ソースはここにあり、自分でビルドできます。"],
 h_fb="フィードバック", fb="直りましたか？ 直りませんでしたか？ [Issueを作成]({url}/issues/new/choose)してください。",
 h_dev="開発者向け", dev=["Mod本体。Cのファイル1つです。`src/build.bat`でビルドとチェックを行います。", "2つの問題をゲーム内で再現し、ゲームの動作を記録するテスト用DLL。", "`readme.py`がこれらのREADMEを書き出します。"],
 h_sup="支援", sup="Modは無料です。おかげで遊べた、お礼がしたいという方は、[Ko-fiでコーヒーをおごって]({kofi})いただけるとうれしいです。ありがとうございます！",
 fan="ファンによる制作物で、フロム・ソフトウェアおよびActivisionとは関係なく、承認も受けていません。"),
"ko": dict(
 tag="PC판 세키로(Sekiro: Shadows Die Twice)가 컨트롤러를 전혀 인식하지 못하는 문제를 고칩니다.",
 sub="파일 하나면 되고 설정할 것이 없습니다. 어떤 컨트롤러를 연결해도 작동하지 않는 PC를 위한 모드입니다.",
 dl="모드 다운로드", rep="결과 알려주기", don="후원하기",
 h_sym="이런 문제인가요?", sym="Windows와 다른 게임은 컨트롤러를 인식하는데 세키로만 무시합니다. 다른 컨트롤러로 바꾸거나 재설치하거나 다시 연결해도 그대로이고, 같은 컨트롤러가 다른 PC의 세키로에서는 작동합니다.",
 h_inst="설치", inst=["[Releases]({url}/releases/latest)에서 `SekiroControllerFix.zip`을 다운로드합니다.", "`sekiro.exe`가 있는 폴더에 `xinput1_3.dll`을 풉니다(Steam: 세키로 우클릭 > 관리 > 로컬 파일 보기).", "게임을 실행합니다."],
 rem="제거하려면 그 폴더에서 `xinput1_3.dll`을 삭제하세요. 게임 파일은 수정하지 않습니다. `dinput8.dll`이라는 이름을 쓰지 않으므로 Mod Engine과 함께 쓸 수 있습니다.",
 h_why="원인", why="세키로는 DirectInput 컨트롤러 목록을 만들고, 그중 어떤 것이 Xbox 컨트롤러인지 Windows에 (WMI로) 물어본 뒤 그것을 XInput으로 읽습니다. PC의 두 가지 문제가 이 과정을 망가뜨립니다.",
 why1="**다른 장치가 컨트롤러로 등록된 경우**(vJoy 같은 가상 컨트롤러, 일부 아날로그 키보드, 중복 항목). 그 장치가 먼저 나오면 게임은 그것을 열고 진짜 컨트롤러를 무시합니다.",
 why2="**WMI 조회가 실패하는 경우.** 게임이 Xbox 컨트롤러를 DirectInput으로 열어 버리고 반응하지 않습니다.",
 why3="둘 다 컨트롤러가 아니라 PC에 달린 문제입니다. 그래서 컨트롤러를 바꿔도 소용이 없습니다.",
 h_does="모드가 하는 일", does1="모든 DirectInput 컨트롤러를 게임에서 숨깁니다. 다른 장치가 자리를 차지할 수 없고 WMI 조회도 필요 없어집니다.",
 does2="항상 연결된 XInput 컨트롤러 하나만 게임에 보여 주고, 실제로 사용 중인 컨트롤러의 입력을 전달합니다. 플레이 중에 켜거나 뽑거나 다른 것으로 바꿀 수 있습니다.",
 h_test="테스트", th=["세키로 1.06 안에서", "컨트롤러가 반응하나요?"], rows=["재현 없음, 모드 없음", "가짜 컨트롤러, 모드 없음", "고장 난 WMI 조회, 모드 없음", "두 문제 모두, 수정 적용"], yes="예", no="아니요",
 note="문제는 PC 한 대에서 **재현한** 것이며, 유선 Xbox 컨트롤러와 Steam 입력을 사용했습니다. 실제로 이 버그를 겪고 있다면 해결 여부와 상관없이 [결과를 알려 주세요]({url}/issues/new/choose).",
 h_lim="알려진 제한", lim=["PlayStation, Switch 등 Xbox가 아닌 컨트롤러는 세키로의 Steam 입력을 켜야 합니다.", "Windows나 Steam도 컨트롤러를 인식하지 못한다면 도움이 되지 않습니다.", "`xinput1_3.dll`이라는 이름을 쓰는 다른 모드와 함께 쓸 수 없습니다.", "DLL에 서명이 없어 백신이 경고할 수 있습니다. 소스가 여기 있으니 직접 빌드할 수 있습니다."],
 h_fb="피드백", fb="해결되었나요, 아닌가요? [이슈를 남겨 주세요]({url}/issues/new/choose).",
 h_dev="개발자용", dev=["모드 본체. C 파일 하나입니다. `src/build.bat`이 빌드하고 검사를 실행합니다.", "두 문제를 게임 안에서 재현하고 게임의 동작을 기록하는 테스트용 DLL.", "`readme.py`가 이 README들을 작성합니다."],
 h_sup="후원", sup="모드는 무료입니다. 덕분에 게임을 할 수 있게 되어 고마움을 전하고 싶다면 [Ko-fi에서 커피 한 잔]({kofi})을 사 주세요. 감사합니다!",
 fan="팬이 만든 모드이며 FromSoftware 및 Activision과 관련이 없고 승인을 받지 않았습니다."),
"zh": dict(
 tag="修复 PC 版《只狼：影逝二度》完全检测不到手柄的问题。",
 sub="只有一个文件，无需任何设置。适用于无论接什么手柄都不起作用的电脑。",
 dl="下载 Mod", rep="告诉我是否有效", don="捐助",
 h_sym="你遇到的是这个问题吗？", sym="Windows 和其他游戏都能识别手柄，只有《只狼》毫无反应。换手柄、重装游戏、重新连接都没有用，而同一个手柄在另一台电脑的《只狼》里却正常。",
 h_inst="安装", inst=["从 [Releases]({url}/releases/latest) 下载 `SekiroControllerFix.zip`。", "把 `xinput1_3.dll` 解压到 `sekiro.exe` 所在的文件夹（Steam：右键《只狼》> 管理 > 浏览本地文件）。", "启动游戏。"],
 rem="要卸载，删除该文件夹里的 `xinput1_3.dll` 即可。不修改任何游戏文件。它不使用 `dinput8.dll` 这个文件名，因此可以与 Mod Engine 共存。",
 h_why="原因", why="《只狼》会列出 DirectInput 手柄，并通过 WMI 向 Windows 查询其中哪些是 Xbox 手柄，再用 XInput 读取它们。电脑上的两种情况会破坏这个过程：",
 why1="**有别的设备把自己注册成了手柄**（vJoy 等虚拟手柄、某些模拟轴键盘、重复的条目）。如果它排在第一位，游戏就会打开它，而忽略真正的手柄。",
 why2="**WMI 查询失败。** 游戏会改用 DirectInput 打开 Xbox 手柄，并且对它没有反应。",
 why3="两者都取决于电脑，而不是手柄，所以换手柄没有用。",
 h_does="Mod 做了什么", does1="对游戏隐藏所有 DirectInput 手柄，这样别的设备无法占用你的位置，也不再需要 WMI 查询。",
 does2="只向游戏提供一个始终连接的 XInput 手柄，并把你正在使用的手柄的输入传给它。游戏过程中可以随时开启、拔掉或更换手柄。",
 h_test="测试", th=["在《只狼》1.06 中", "手柄有反应吗？"], rows=["不模拟问题，无 Mod", "虚假手柄，无 Mod", "WMI 查询损坏，无 Mod", "两个问题同时存在，使用修复"], yes="有", no="没有",
 note="这些问题是在一台电脑上**模拟**出来的，使用有线 Xbox 手柄和 Steam 输入。如果你真的遇到了这个 bug，无论是否有效，都欢迎[反馈结果]({url}/issues/new/choose)。",
 h_lim="已知限制", lim=["PlayStation、Switch 等非 Xbox 手柄需要为《只狼》启用 Steam 输入。", "如果 Windows 或 Steam 也看不到手柄，则无法解决。", "不能与同样使用 `xinput1_3.dll` 文件名的其他 Mod 一起使用。", "DLL 没有数字签名，杀毒软件可能会报警。源代码就在这里，你可以自行编译。"],
 h_fb="反馈", fb="有效还是无效？[提交一个 issue]({url}/issues/new/choose)。",
 h_dev="开发者", dev=["Mod 本体，只有一个 C 文件。`src/build.bat` 会编译并运行检查。", "测试用 DLL，在游戏内模拟这两个问题并记录游戏的行为。", "`readme.py` 生成这些 README。"],
 h_sup="支持", sup="Mod 是免费的。如果它让你玩上了游戏，想表示感谢，可以[在 Ko-fi 请我喝杯咖啡]({kofi})。谢谢！",
 fan="粉丝作品，与 FromSoftware 和 Activision 无关，也未获其认可。"),
"zh-TW": dict(
 tag="修正 PC 版《隻狼：暗影雙死》完全偵測不到控制器的問題。",
 sub="只有一個檔案，不需任何設定。適用於不管接哪支控制器都沒有作用的電腦。",
 dl="下載 Mod", rep="告訴我是否有效", don="贊助",
 h_sym="你遇到的是這個問題嗎？", sym="Windows 和其他遊戲都能辨識控制器，只有《隻狼》毫無反應。換控制器、重新安裝、重新連接都沒有用，而同一支控制器在另一台電腦的《隻狼》裡卻正常。",
 h_inst="安裝", inst=["從 [Releases]({url}/releases/latest) 下載 `SekiroControllerFix.zip`。", "把 `xinput1_3.dll` 解壓縮到 `sekiro.exe` 所在的資料夾（Steam：在《隻狼》上按右鍵 > 管理 > 瀏覽本機檔案）。", "啟動遊戲。"],
 rem="要移除，刪除該資料夾裡的 `xinput1_3.dll` 即可。不修改任何遊戲檔案。它不使用 `dinput8.dll` 這個檔名，因此可以和 Mod Engine 共存。",
 h_why="原因", why="《隻狼》會列出 DirectInput 控制器，並透過 WMI 向 Windows 查詢其中哪些是 Xbox 控制器，再用 XInput 讀取它們。電腦上的兩種情況會破壞這個過程：",
 why1="**有別的裝置把自己註冊成控制器**（vJoy 等虛擬控制器、某些類比鍵盤、重複的項目）。如果它排在第一位，遊戲就會開啟它，而忽略真正的控制器。",
 why2="**WMI 查詢失敗。** 遊戲會改用 DirectInput 開啟 Xbox 控制器，並且對它沒有反應。",
 why3="兩者都取決於電腦，而不是控制器，所以換控制器沒有用。",
 h_does="Mod 做了什麼", does1="對遊戲隱藏所有 DirectInput 控制器，這樣別的裝置無法占用你的位置，也不再需要 WMI 查詢。",
 does2="只向遊戲提供一支始終連接的 XInput 控制器，並把你正在使用的控制器的輸入傳給它。遊戲途中可以隨時開啟、拔除或更換控制器。",
 h_test="測試", th=["在《隻狼》1.06 中", "控制器有反應嗎？"], rows=["不模擬問題，無 Mod", "虛假控制器，無 Mod", "WMI 查詢損壞，無 Mod", "兩個問題同時存在，使用修正"], yes="有", no="沒有",
 note="這些問題是在一台電腦上**模擬**出來的，使用有線 Xbox 控制器和 Steam 輸入。如果你真的遇到這個 bug，無論是否有效，都歡迎[回報結果]({url}/issues/new/choose)。",
 h_lim="已知限制", lim=["PlayStation、Switch 等非 Xbox 控制器需要為《隻狼》啟用 Steam 輸入。", "如果 Windows 或 Steam 也看不到控制器，則無法解決。", "不能與同樣使用 `xinput1_3.dll` 檔名的其他 Mod 一起使用。", "DLL 沒有數位簽章，防毒軟體可能會警告。原始碼就在這裡，你可以自行編譯。"],
 h_fb="意見回饋", fb="有效還是無效？[建立一個 issue]({url}/issues/new/choose)。",
 h_dev="開發者", dev=["Mod 本體，只有一個 C 檔案。`src/build.bat` 會編譯並執行檢查。", "測試用 DLL，在遊戲內模擬這兩個問題並記錄遊戲的行為。", "`readme.py` 產生這些 README。"],
 h_sup="支持", sup="Mod 是免費的。如果它讓你玩到了遊戲，想表達感謝，可以[在 Ko-fi 請我喝杯咖啡]({kofi})。謝謝！",
 fan="粉絲作品，與 FromSoftware 和 Activision 無關，也未獲其認可。"),
}

# h_faq, then (question, answer) pairs and the search terms of each language. Also used by site.py.
FAQ = {
"en": ("Frequently asked questions", [
  ("Sekiro does not detect my Xbox controller. Will this fix it?", "If Windows and other games see the controller and only Sekiro ignores it, that is the case this mod is made for."),
  ("Does it work with PS4, PS5 (DualSense) or Switch Pro controllers?", "Through Steam Input: in Steam, right-click Sekiro > Properties > Controller and enable it. So far it has only been tested with an Xbox controller."),
  ("How do I know if another device is the cause?", "Press Win+R, type `joy.cpl` and press Enter. If the list shows anything besides your controller, that device may be the one Sekiro is listening to.")],
  "Sekiro controller not working, Sekiro not detecting controller, Sekiro controller fix PC, Sekiro Xbox controller not working, Sekiro PS4 controller, Sekiro PS5 DualSense, Sekiro gamepad not detected, Sekiro vJoy"),
"es": ("Preguntas frecuentes", [
  ("Sekiro no detecta mi mando de Xbox. ¿Esto lo arregla?", "Si Windows y otros juegos ven el mando y solo Sekiro lo ignora, ese es justo el caso para el que está hecho este mod."),
  ("¿Funciona con mandos de PS4, PS5 (DualSense) o Switch Pro?", "A través de Steam Input: en Steam, clic derecho en Sekiro > Propiedades > Mando y actívalo. Por ahora solo se ha probado con un mando de Xbox."),
  ("¿Cómo sé si la culpa es de otro dispositivo?", "Pulsa Win+R, escribe `joy.cpl` y pulsa Intro. Si en la lista aparece algo además de tu mando, puede que Sekiro le esté haciendo caso a ese dispositivo.")],
  "Sekiro no detecta el mando, Sekiro mando no funciona PC, Sekiro no reconoce el mando, solución mando Sekiro, Sekiro mando Xbox, Sekiro mando PS4, Sekiro mando PS5"),
"fr": ("Questions fréquentes", [
  ("Sekiro ne détecte pas ma manette Xbox. Ce mod règle-t-il le problème ?", "Si Windows et les autres jeux voient la manette et que seul Sekiro l'ignore, c'est exactement le cas pour lequel ce mod est fait."),
  ("Fonctionne-t-il avec les manettes PS4, PS5 (DualSense) ou Switch Pro ?", "Via Steam Input : dans Steam, clic droit sur Sekiro > Propriétés > Manette, puis activez-le. Pour l'instant, il n'a été testé qu'avec une manette Xbox."),
  ("Comment savoir si un autre périphérique est en cause ?", "Appuyez sur Win+R, tapez `joy.cpl` et validez. Si la liste affiche autre chose que votre manette, c'est peut-être ce périphérique que Sekiro écoute.")],
  "Sekiro manette ne fonctionne pas PC, Sekiro manette non détectée, Sekiro ne reconnaît pas la manette, Sekiro manette Xbox, Sekiro manette PS4, Sekiro manette PS5"),
"de": ("Häufige Fragen", [
  ("Sekiro erkennt meinen Xbox-Controller nicht. Hilft dieser Mod?", "Wenn Windows und andere Spiele den Controller sehen und nur Sekiro ihn ignoriert, ist das genau der Fall, für den dieser Mod gemacht ist."),
  ("Funktioniert er mit PS4-, PS5- (DualSense) oder Switch-Pro-Controllern?", "Über Steam Input: in Steam Rechtsklick auf Sekiro > Eigenschaften > Controller und aktivieren. Getestet wurde bisher nur mit einem Xbox-Controller."),
  ("Woran erkenne ich, ob ein anderes Gerät schuld ist?", "Drücke Win+R, gib `joy.cpl` ein und bestätige. Steht in der Liste etwas anderes als dein Controller, hört Sekiro womöglich auf dieses Gerät.")],
  "Sekiro Controller funktioniert nicht PC, Sekiro erkennt Controller nicht, Sekiro Controller wird nicht erkannt, Sekiro Xbox Controller, Sekiro PS4 Controller, Sekiro PS5 Controller"),
"it": ("Domande frequenti", [
  ("Sekiro non rileva il mio controller Xbox. Questa mod risolve?", "Se Windows e gli altri giochi vedono il controller e solo Sekiro lo ignora, è proprio il caso per cui è fatta questa mod."),
  ("Funziona con i controller PS4, PS5 (DualSense) o Switch Pro?", "Tramite Steam Input: in Steam, clic destro su Sekiro > Proprietà > Controller e attivalo. Per ora è stata provata solo con un controller Xbox."),
  ("Come capisco se la colpa è di un altro dispositivo?", "Premi Win+R, scrivi `joy.cpl` e premi Invio. Se nell'elenco compare qualcosa oltre al tuo controller, forse Sekiro sta ascoltando quel dispositivo.")],
  "Sekiro controller non funziona PC, Sekiro non rileva il controller, Sekiro non riconosce il controller, Sekiro controller Xbox, Sekiro controller PS4, Sekiro controller PS5"),
"pt": ("Perguntas frequentes", [
  ("O Sekiro não detecta meu controle de Xbox. Este mod resolve?", "Se o Windows e outros jogos veem o controle e só o Sekiro o ignora, é exatamente o caso para o qual este mod foi feito."),
  ("Funciona com controles de PS4, PS5 (DualSense) ou Switch Pro?", "Pelo Steam Input: na Steam, clique direito em Sekiro > Propriedades > Controle e ative. Por enquanto só foi testado com um controle de Xbox."),
  ("Como sei se a culpa é de outro dispositivo?", "Pressione Win+R, digite `joy.cpl` e aperte Enter. Se a lista mostrar algo além do seu controle, talvez o Sekiro esteja ouvindo esse dispositivo.")],
  "Sekiro controle não funciona PC, Sekiro não detecta o controle, Sekiro não reconhece o controle, Sekiro controle Xbox, Sekiro controle PS4, Sekiro controle PS5"),
"ru": ("Частые вопросы", [
  ("Sekiro не видит мой геймпад Xbox. Мод поможет?", "Если Windows и другие игры видят геймпад, а игнорирует его только Sekiro, мод сделан именно для этого случая."),
  ("Работает ли он с геймпадами PS4, PS5 (DualSense) или Switch Pro?", "Через Steam Input: в Steam правый клик по Sekiro > Свойства > Контроллер, затем включите его. Пока мод проверен только с геймпадом Xbox."),
  ("Как понять, что виновато другое устройство?", "Нажмите Win+R, введите `joy.cpl` и нажмите Enter. Если в списке есть что-то кроме вашего геймпада, возможно, Sekiro слушает именно это устройство.")],
  "Sekiro не видит геймпад, Sekiro не работает геймпад ПК, Sekiro не видит джойстик, Sekiro геймпад Xbox, Sekiro геймпад PS4, Sekiro DualSense"),
"ja": ("よくある質問", [
  ("SEKIROがXboxコントローラーを認識しません。これで直りますか？", "Windowsや他のゲームでは認識され、SEKIROだけが反応しない場合は、まさにこのModの対象です。"),
  ("PS4、PS5（DualSense）、Switch Proコントローラーでも使えますか？", "Steam入力を使います。SteamでSEKIROを右クリック > プロパティ > コントローラーから有効にしてください。今のところXboxコントローラーでのみテストしています。"),
  ("別のデバイスが原因かどうかは、どうすればわかりますか？", "Win+Rを押し、`joy.cpl`と入力してEnterを押します。使っているコントローラー以外のものが表示されたら、SEKIROがそのデバイスを見ている可能性があります。")],
  "SEKIRO コントローラー 認識しない, SEKIRO コントローラー 反応しない PC, 隻狼 コントローラー 効かない, SEKIRO PC パッド, SEKIRO PS4コントローラー, SEKIRO DualSense"),
"ko": ("자주 묻는 질문", [
  ("세키로가 Xbox 컨트롤러를 인식하지 못합니다. 이걸로 해결되나요?", "Windows와 다른 게임은 컨트롤러를 인식하는데 세키로만 무시한다면, 바로 그런 경우를 위해 만든 모드입니다."),
  ("PS4, PS5(DualSense), Switch Pro 컨트롤러도 되나요?", "Steam 입력을 통해 됩니다. Steam에서 세키로 우클릭 > 속성 > 컨트롤러에서 켜세요. 지금까지는 Xbox 컨트롤러로만 테스트했습니다."),
  ("다른 장치가 원인인지 어떻게 알 수 있나요?", "Win+R을 누르고 `joy.cpl`을 입력한 뒤 Enter를 누르세요. 목록에 내 컨트롤러 말고 다른 것이 있다면 세키로가 그 장치를 보고 있을 수 있습니다.")],
  "세키로 컨트롤러 인식 안됨, 세키로 패드 인식 안됨, 세키로 컨트롤러 안됨 PC, 세키로 엑박 패드, 세키로 PS4 패드, 세키로 듀얼센스"),
"zh": ("常见问题", [
  ("《只狼》检测不到我的 Xbox 手柄，这个 Mod 能解决吗？", "如果 Windows 和其他游戏都能看到手柄，只有《只狼》没有反应，这正是本 Mod 针对的情况。"),
  ("支持 PS4、PS5（DualSense）或 Switch Pro 手柄吗？", "通过 Steam 输入支持：在 Steam 中右键《只狼》> 属性 > 控制器，将其启用。目前只用 Xbox 手柄测试过。"),
  ("怎样判断是不是别的设备造成的？", "按 Win+R，输入 `joy.cpl` 并回车。如果列表里除了你的手柄还有别的东西，《只狼》可能正在读取那个设备。")],
  "只狼 手柄没反应, 只狼 手柄不能用, 只狼 检测不到手柄, 只狼 PC 手柄, 只狼 Xbox 手柄, 只狼 PS4 手柄, 只狼 PS5 手柄"),
"zh-TW": ("常見問題", [
  ("《隻狼》偵測不到我的 Xbox 控制器，這個 Mod 能解決嗎？", "如果 Windows 和其他遊戲都能看到控制器，只有《隻狼》沒有反應，這正是本 Mod 針對的情況。"),
  ("支援 PS4、PS5（DualSense）或 Switch Pro 控制器嗎？", "透過 Steam 輸入支援：在 Steam 中對《隻狼》按右鍵 > 內容 > 控制器，將其啟用。目前只用 Xbox 控制器測試過。"),
  ("怎麼判斷是不是別的裝置造成的？", "按 Win+R，輸入 `joy.cpl` 並按 Enter。如果清單裡除了你的控制器還有別的東西，《隻狼》可能正在讀取那個裝置。")],
  "隻狼 手把沒反應, 隻狼 手把不能用, 隻狼 偵測不到手把, 隻狼 控制器 PC, 隻狼 Xbox 手把, 隻狼 PS4 手把, 隻狼 PS5 手把"),
}

def page(lang):
    t = T[lang]; up = "" if lang == "en" else "../"
    path = lambda l: up + ("README.md" if l == "en" else f"readme/README.{l}.md")
    langs = " ·\n  ".join(f"<b>{n}</b>" if l == lang else f'<a href="{path(l)}">{n}</a>' for l, n in NAMES.items())
    rows = "\n".join(f"| {r} | {'✅ ' + t['yes'] if i in (0, 3) else '❌ ' + t['no']} |" for i, r in enumerate(t["rows"]))
    steps = "\n".join(f"{i}. {s}" for i, s in enumerate(t["inst"], 1))
    lims = "\n".join(f"- {x}" for x in t["lim"])
    faq = "\n\n".join(f"**{q}**<br>\n{a}" for q, a in FAQ[lang][1])
    badge = "https://img.shields.io"
    s = f"""<!-- Written by tools/readme.py: edit there, not here. -->
<p align="center">
  <img src="{up}docs/banner.png" width="860" alt="{t['tag']}">
</p>

<h1 align="center">Sekiro Controller Fix</h1>

<p align="center">
  <b>{t['tag']}</b><br>
  {t['sub']}
</p>

<p align="center">
  <a href="{{url}}/releases/latest"><img src="{badge}/github/v/release/mrtinotano/SekiroControllerFix?style=flat-square&label=mod&color=b3392f" alt="mod"></a>
  <a href="{{url}}/releases"><img src="{badge}/github/downloads/mrtinotano/SekiroControllerFix/total?style=flat-square&color=4a4a4a" alt="downloads"></a>
  <img src="{badge}/badge/languages-{len(T)}-4a4a4a?style=flat-square" alt="{len(T)}">
  <a href="{up}LICENSE"><img src="{badge}/github/license/mrtinotano/SekiroControllerFix?style=flat-square&color=4a4a4a" alt="MIT"></a>
  <a href="{{kofi}}"><img src="{badge}/badge/Ko--fi-support-FF5E5B?style=flat-square&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>
</p>

<p align="center">
  {langs}
</p>

<p align="center">
  <a href="{{url}}/releases/latest"><b>{t['dl']}</b></a> ·
  <a href="https://www.nexusmods.com/sekiro/mods/3094">Nexus Mods</a> ·
  <a href="{{url}}/issues/new/choose">{t['rep']}</a> ·
  <a href="{{kofi}}">{t['don']}</a>
</p>

## {t['h_sym']}
{t['sym']}

## {t['h_inst']}
{steps}

{t['rem']}

## {t['h_why']}
{t['why']}

- {t['why1']}
- {t['why2']}

{t['why3']}

## {t['h_does']}
- {t['does1']}
- {t['does2']}

## {t['h_test']}
| {t['th'][0]} | {t['th'][1]} |
|---|---|
{rows}

{t['note']}

## {t['h_lim']}
{lims}

## {FAQ[lang][0]}
{faq}

## {t['h_fb']}
{t['fb']}

## {t['h_dev']}
| | |
|---|---|
| `src/` | {t['dev'][0]} |
| `repro/` | {t['dev'][1]} |
| `tools/` | {t['dev'][2]} |

## {t['h_sup']}
{t['sup']}

<a href="{{kofi}}"><img src="{badge}/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>

<sub>{t['fan']}</sub>

<sub>{FAQ[lang][2]}</sub>
"""
    return s.replace("{url}", URL).replace("{kofi}", KOFI)

if __name__ == "__main__":
    assert set(T) == set(NAMES) == set(FAQ) and all(len(f[1]) == 3 for f in FAQ.values()) and all(T[l].keys() == T["en"].keys() for l in T)
    for l in T:
        assert [len(T[l][k]) for k in ("inst", "th", "rows", "lim", "dev")] == [3, 2, 4, 4, 3], l
        out = ROOT / ("README.md" if l == "en" else f"readme/README.{l}.md")
        text = page(l); assert "{" not in text, l
        out.write_text(text, encoding="utf-8", newline="\n")
    print(len(T), "READMEs")
