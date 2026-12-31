"""Writes docs/ (GitHub Pages): one static page per language, with the texts of readme.py, plus the sitemap."""
import html, json, re
from readme import T, FAQ, NAMES, ROOT, URL, SITE, KOFI
NEXUS = "https://www.nexusmods.com/sekiro/mods/3094"
ZIP = URL + "/releases/latest/download/SekiroControllerFix.zip"
HREFLANG = {"pt": "pt-BR", "zh": "zh-Hans", "zh-TW": "zh-Hant"}
# <title> and meta description: the words people search for
SEO = {
"en": ("Sekiro Controller Not Working on PC? Fix for Controllers Not Detected", "Sekiro does not detect your controller on PC, but other games do? Free one-file mod that fixes it. For Xbox controllers, and PS4, PS5 or Switch ones through Steam Input."),
"es": ("¿Sekiro no detecta el mando en PC? Solución con un solo archivo", "¿Sekiro no detecta tu mando en PC, pero otros juegos sí? Mod gratis de un solo archivo que lo arregla. Para mandos de Xbox, y de PS4, PS5 o Switch con Steam Input."),
"fr": ("Sekiro ne détecte pas la manette sur PC ? La solution", "Sekiro ne détecte pas votre manette sur PC, alors que les autres jeux oui ? Mod gratuit d'un seul fichier qui règle le problème. Manettes Xbox, et PS4, PS5 ou Switch via Steam Input."),
"de": ("Sekiro erkennt den Controller am PC nicht? Hier ist der Fix", "Sekiro erkennt deinen Controller am PC nicht, andere Spiele aber schon? Kostenloser Mod mit nur einer Datei. Für Xbox-Controller sowie PS4, PS5 und Switch über Steam Input."),
"it": ("Sekiro non rileva il controller su PC? Ecco la soluzione", "Sekiro non rileva il controller su PC, ma gli altri giochi sì? Mod gratuita di un solo file che risolve. Per controller Xbox, e PS4, PS5 o Switch tramite Steam Input."),
"pt": ("Sekiro não detecta o controle no PC? Veja a solução", "O Sekiro não detecta seu controle no PC, mas outros jogos sim? Mod grátis de um único arquivo que resolve. Para controles de Xbox, e PS4, PS5 ou Switch pelo Steam Input."),
"ru": ("Sekiro не видит геймпад на ПК? Решение проблемы", "Sekiro не видит геймпад на ПК, а другие игры видят? Бесплатный мод из одного файла. Для геймпадов Xbox, а также PS4, PS5 и Switch через Steam Input."),
"ja": ("SEKIROがコントローラーを認識しない？ PC版の修正Mod", "PC版SEKIROだけがコントローラーを認識しない、反応しない。そんな不具合を直す無料Modです。ファイル1つで設定不要。Xbox用のほか、PS4・PS5・SwitchもSteam入力で対応。"),
"ko": ("세키로 컨트롤러 인식 안됨? PC 패드 문제 해결 모드", "PC판 세키로만 컨트롤러(패드)를 인식하지 못하나요? 파일 하나로 해결하는 무료 모드입니다. Xbox 패드, 그리고 Steam 입력을 통한 PS4, PS5, Switch 패드용."),
"zh": ("只狼手柄没反应？PC 版检测不到手柄的修复 Mod", "PC 版《只狼》检测不到手柄，而其他游戏正常？免费 Mod，只有一个文件，无需设置。适用于 Xbox 手柄，PS4、PS5、Switch 手柄可通过 Steam 输入使用。"),
"zh-TW": ("隻狼手把沒反應？PC 版偵測不到控制器的修正 Mod", "PC 版《隻狼》偵測不到手把，而其他遊戲正常？免費 Mod，只有一個檔案，不需設定。適用於 Xbox 手把，PS4、PS5、Switch 手把可透過 Steam 輸入使用。"),
}
CSS = """:root{color-scheme:dark}*{box-sizing:border-box}
body{margin:0;background:#121113;color:#d8d2c8;font:17px/1.65 system-ui,"Segoe UI",Roboto,"Noto Sans",sans-serif}
main,nav,footer{max-width:46rem;margin:auto;padding:0 1.25rem}
nav{display:flex;flex-wrap:wrap;gap:.25rem 1rem;padding-top:1rem;font-size:.9rem}
a{color:#f0988c}a:hover{color:#fff}nav [aria-current]{color:#fff;font-weight:600}
img{display:block;width:100%;height:auto;margin:1rem 0 2rem;border-radius:10px}
h1{font:700 clamp(1.8rem,5vw,2.6rem)/1.2 Georgia,"Noto Serif",serif;color:#fff;margin:0 0 1rem;text-wrap:balance}
h2{font:700 1.45rem/1.3 Georgia,"Noto Serif",serif;color:#fff;margin:2.6rem 0 .6rem}h3{font-size:1.05rem;color:#fff;margin:1.4rem 0 .2rem}
p{margin:.6rem 0}li{margin:.4rem 0}code{background:#2a272c;padding:.1em .35em;border-radius:4px;font-size:.9em;overflow-wrap:anywhere}
.go{display:flex;flex-wrap:wrap;gap:.75rem;margin:1.5rem 0}.go a{padding:.7rem 1.3rem;border-radius:8px;border:1px solid #6b5f5c;color:#fff;text-decoration:none;font-weight:600}
.go a:first-child{background:#b3392f;border-color:#b3392f}.go a:hover{border-color:#fff}a:focus-visible{outline:3px solid #fff;outline-offset:2px}
.t{overflow-x:auto}table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid #3a363c}
footer{margin-top:3rem;padding-bottom:3rem;font-size:.85rem;color:#a59d93}"""

def link(l): return SITE + ("" if l == "en" else l.lower() + "/")
def inline(s):
    s = html.escape(s.replace("{url}", URL).replace("{kofi}", KOFI), quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s); s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)
def plain(s): return s.replace("`", "")
ALT = "".join(f'<link rel="alternate" hreflang="{HREFLANG.get(l, l)}" href="{link(l)}">' for l in NAMES) + f'<link rel="alternate" hreflang="x-default" href="{SITE}">'

def page(l):
    t, (title, desc), (h_faq, faq, _) = T[l], SEO[l], FAQ[l]; p = inline; e = html.escape
    li = lambda xs: "".join(f"<li>{p(x)}</li>" for x in xs)
    rows = "".join(f"<tr><td>{p(r)}</td><td>{'✅ ' + t['yes'] if i in (0, 3) else '❌ ' + t['no']}</td></tr>" for i, r in enumerate(t["rows"]))
    ld = [{"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Sekiro Controller Fix", "description": desc, "url": link(l),
           "applicationCategory": "GameApplication", "operatingSystem": "Windows", "downloadUrl": ZIP, "image": SITE + "banner.jpg", "isAccessibleForFree": True,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": {"@type": "Person", "name": "mrtinotano", "url": "https://github.com/mrtinotano"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]}]
    nav = "".join(f'<a href="{link(x)}" lang="{HREFLANG.get(x, x)}"{" aria-current=page" if x == l else ""}>{n}</a>' for x, n in NAMES.items())
    return f"""<!DOCTYPE html>
<!-- Written by tools/site.py: edit there, not here. -->
<html lang="{HREFLANG.get(l, l)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{link(l)}">
{ALT}
<meta property="og:type" content="website"><meta property="og:site_name" content="Sekiro Controller Fix">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{link(l)}">
<meta property="og:image" content="{SITE}banner.jpg"><meta property="og:image:width" content="1280"><meta property="og:image:height" content="720">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🎮</text></svg>">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>
<style>{CSS}</style></head><body>
<nav>{nav}</nav>
<main>
<img src="{SITE}banner.jpg" width="1280" height="720" alt="Sekiro Controller Fix">
<h1>{e(title)}</h1>
<p><b>{p(t['tag'])}</b> {p(t['sub'])}</p>
<div class="go"><a href="{ZIP}">{p(t['dl'])}</a><a href="{NEXUS}">Nexus Mods</a><a href="{URL}">GitHub</a></div>
<h2>{p(t['h_sym'])}</h2><p>{p(t['sym'])}</p>
<h2>{p(t['h_inst'])}</h2><ol>{li(t['inst'])}</ol><p>{p(t['rem'])}</p>
<h2>{p(t['h_why'])}</h2><p>{p(t['why'])}</p><ul>{li([t['why1'], t['why2']])}</ul><p>{p(t['why3'])}</p>
<h2>{p(t['h_does'])}</h2><ul>{li([t['does1'], t['does2']])}</ul>
<h2>{p(t['h_test'])}</h2><div class="t"><table><tr><th>{p(t['th'][0])}</th><th>{p(t['th'][1])}</th></tr>{rows}</table></div><p>{p(t['note'])}</p>
<h2>{p(t['h_lim'])}</h2><ul>{li(t['lim'])}</ul>
<h2>{p(h_faq)}</h2>{"".join(f"<h3>{p(q)}</h3><p>{p(a)}</p>" for q, a in faq)}
<h2>{p(t['h_sup'])}</h2><p>{p(t['sup'])}</p>
</main>
<footer>{p(t['fan'])}</footer>
</body></html>
"""

if __name__ == "__main__":
    docs = ROOT / "docs"; assert set(SEO) == set(T)
    for l in T:
        out = docs / ("" if l == "en" else l.lower()) / "index.html"; out.parent.mkdir(parents=True, exist_ok=True)
        text = page(l); assert "{url}" not in text and "**" not in text and "`" not in text, l
        out.write_text(text, encoding="utf-8", newline="\n")
    alt = ALT.replace("<link ", "<xhtml:link ").replace('">', '"/>')
    urls = "\n".join(f"<url><loc>{link(l)}</loc>{alt}</url>" for l in T)
    (docs / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}\n</urlset>\n', encoding="utf-8", newline="\n")
    (docs / ".nojekyll").touch(); print(len(T), "pages")
