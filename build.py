# -*- coding: utf-8 -*-
"""Trang 1 game Jolly Snow Tumble (kiểu crosswordle.vercel.app) cho Vercel.
Chạy: python3 build.py  -> sinh index.html (es), en/index.html, sitemap.xml, robots.txt
Đổi SITE nếu tên miền Vercel khác.
"""
import json, os, datetime, html

SITE = "https://jolly-snow-tumble.vercel.app"
MAIN = "https://jajagaming.com"
GAME = f"{MAIN}/games/jolly-snow-tumble/index.html"
THUMB = f"{MAIN}/assets/thumbs/jolly-snow-tumble.webp"
ROOT = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today().isoformat()

T = {
 "es": {
  "path": "", "lang": "es",
  "title": "Jolly Snow Tumble - Juego de Papá Noel gratis online",
  "desc": "Juega gratis a Jolly Snow Tumble: ayuda a Papá Noel a entregar regalos y rescatar a sus 9 renos en 9 niveles nevados. Juego de plataformas navideño sin descargas, en el teléfono o la PC.",
  "nav": ["Jugar", "Niveles", "Cómo jugar"],
  "help_t": "Cómo jugar", "skip": "Saltar", "next": "Siguiente →", "done": "¡A jugar!",
  "help": [
   ("Objetivo", "<p>Papá Noel se quedó sin trineo. <b>Entrega un regalo a cada niño</b> del nivel, <b>libera al reno</b> y súbete al trineo para pasar al siguiente.</p><p>Son <b>9 niveles</b>, uno por cada reno: de Dasher a Rudolph.</p>"),
   ("Controles", "<p><b>PC:</b> corre con <kbd>A</kbd> <kbd>D</kbd> o <kbd>←</kbd> <kbd>→</kbd>, salta y trepa con <kbd>W</kbd>, <kbd>↑</kbd> o <kbd>Espacio</kbd>, baja con <kbd>S</kbd> o <kbd>↓</kbd>. <kbd>R</kbd> reinicia el nivel y <kbd>P</kbd> o <kbd>Esc</kbd> pausa.</p><p><b>Teléfono:</b> usa los botones en pantalla ◀ ▶ para correr, ▲ para saltar y ▼ para bajar.</p>"),
   ("Bordes, cuerdas y faroles", "<p>Salta cerca de una pared nevada y Papá Noel <b>se agarra del borde</b>. Salta hacia una cuerda para colgarte y balancearte. Camina contra cajas o trineos para <b>empujarlos</b>.</p><p>Si caes en una trampa, vuelves al último <b>farol</b> que encendiste. Los regalos entregados no se pierden.</p>"),
   ("Modo Jo-Jo y estrellas", "<p>Entrega regalos y esquiva trampas para llenar la barra del <b>Modo Jo-Jo</b>: durante 5 segundos corres más rápido, saltas más alto y las trampas no te hacen daño (¡menos el agua helada!).</p><p>Termina sin caerte o antes del tiempo objetivo para ganar <b>3 estrellas</b>.</p>"),
  ],
  "lv_t": "Los 9 niveles",
  "levels": [("Dasher", "Acantilado nevado"), ("Dancer", "Cañón de guirnaldas"), ("Prancer", "Rescate en trineo"),
             ("Vixen", "Ladera de avalanchas"), ("Comet", "Taller de menta"), ("Cupid", "Sala de prensas"),
             ("Donder", "Impulso pirotécnico"), ("Blitzen", "Barranco del balancín"), ("Rudolph", "Noche de niebla")],
  "lv_note": "Puedes elegir cualquier nivel desde «9 NIVELES» en el menú del juego.",
  "set_t": "Ajustes", "full": "Pantalla completa", "restart": "Reiniciar juego", "lang_l": "Idioma",
  "copied": "¡Enlace copiado!", "share_text": "¡Ayuda a Papá Noel a rescatar a sus 9 renos! 🎅🦌",
  "ad_k": "JaJaGaming · Juegos gratis", "ad_t": "Más de 40 juegos gratis, sin descargas",
  "ad_p": "Billar, 2048, parchís, sudoku, damas y más. En español, en el teléfono o la PC.", "ad_b": "JUGAR",
  "foot": "Jolly Snow Tumble es un juego de", "main": f"{MAIN}/es/", "page": f"{MAIN}/es/juegos/jolly-snow-tumble/",
  "a_help": "Cómo jugar", "a_lv": "Niveles", "a_share": "Compartir", "a_set": "Ajustes", "a_close": "Cerrar",
 },
 "en": {
  "path": "en/", "lang": "en",
  "title": "Jolly Snow Tumble - Free Santa Claus Platformer Game",
  "desc": "Play Jolly Snow Tumble for free: help Santa deliver presents and rescue his 9 reindeer across 9 snowy levels. A Christmas platformer with no downloads, on phone or PC.",
  "nav": ["Play", "Levels", "How to play"],
  "help_t": "How to play", "skip": "Skip", "next": "Next →", "done": "Let's play!",
  "help": [
   ("Goal", "<p>Santa lost his sleigh. <b>Give a present to every kid</b> in the level, <b>free the reindeer</b> and hop on the sleigh to move on.</p><p>There are <b>9 levels</b>, one for each reindeer: from Dasher to Rudolph.</p>"),
   ("Controls", "<p><b>PC:</b> run with <kbd>A</kbd> <kbd>D</kbd> or <kbd>←</kbd> <kbd>→</kbd>, jump and climb with <kbd>W</kbd>, <kbd>↑</kbd> or <kbd>Space</kbd>, drop with <kbd>S</kbd> or <kbd>↓</kbd>. <kbd>R</kbd> restarts the level and <kbd>P</kbd> or <kbd>Esc</kbd> pauses.</p><p><b>Phone:</b> use the on-screen buttons ◀ ▶ to run, ▲ to jump and ▼ to drop.</p>"),
   ("Ledges, ropes and lanterns", "<p>Jump near a snowy wall and Santa <b>grabs the ledge</b>. Jump at a rope to hang and swing. Walk into crates or sleds to <b>push them</b>.</p><p>Hit a trap and you respawn at the last <b>lantern</b> you lit. Delivered presents are never lost.</p>"),
   ("Jo-Jo Mode and stars", "<p>Deliver presents and dodge traps to fill the <b>Jo-Jo Mode</b> bar: for 5 seconds you run faster, jump higher and traps can't hurt you (except icy water!).</p><p>Finish without falling or under the target time to earn <b>3 stars</b>.</p>"),
  ],
  "lv_t": "The 9 levels",
  "levels": [("Dasher", "Snowy Cliff"), ("Dancer", "Garland Canyon"), ("Prancer", "Sleigh Rescue"),
             ("Vixen", "Avalanche Slope"), ("Comet", "Peppermint Workshop"), ("Cupid", "Press Hall"),
             ("Donder", "Firework Boost"), ("Blitzen", "Seesaw Ravine"), ("Rudolph", "Foggy Night")],
  "lv_note": "You can pick any level from “9 LEVELS” in the game menu.",
  "set_t": "Settings", "full": "Fullscreen", "restart": "Restart game", "lang_l": "Language",
  "copied": "Link copied!", "share_text": "Help Santa rescue his 9 reindeer! 🎅🦌",
  "ad_k": "JaJaGaming · Free games", "ad_t": "40+ free games, no downloads",
  "ad_p": "Pool, 2048, ludo, sudoku, checkers and more. On phone or PC.", "ad_b": "PLAY",
  "foot": "Jolly Snow Tumble is a game by", "main": f"{MAIN}/en/", "page": f"{MAIN}/en/games/jolly-snow-tumble/",
  "a_help": "How to play", "a_lv": "Levels", "a_share": "Share", "a_set": "Settings", "a_close": "Close",
 },
}

ICON = {
 "help": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M9.3 9.2a2.8 2.8 0 0 1 5.4 1c0 1.9-2.7 2.3-2.7 4"/><circle cx="12" cy="17.3" r=".6" fill="currentColor"/></svg>',
 "lv": '<svg viewBox="0 0 24 24"><path d="M5 20V11M10 20V5M15 20v-7M20 20v-4"/></svg>',
 "share": '<svg viewBox="0 0 24 24"><circle cx="18" cy="5.5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="18.5" r="2.5"/><path d="m8.2 10.8 7.6-4.1M8.2 13.2l7.6 4.1"/></svg>',
 "set": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>',
 "x": '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg>',
}

CSS = r"""
:root{--bg:#fff;--ink:#1a1a1b;--mut:#787c7e;--line:#d3d6da;--key:#d3d6da;--green:#6aaa64;--yellow:#c9b458;--red:#c8102e;--card:#fff;--shade:rgba(255,255,255,.55)}
@media (prefers-color-scheme:dark){:root{--bg:#121213;--ink:#f8f8f8;--mut:#9a9a9c;--line:#3a3a3c;--key:#3a3a3c;--card:#1d1d1f;--shade:rgba(0,0,0,.55)}}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--ink)}
body{font:15px/1.5 "Helvetica Neue",Arial,system-ui,sans-serif;display:flex;flex-direction:column;align-items:center;min-height:100vh}
a{color:inherit}
header{width:100%;max-width:960px;display:flex;align-items:center;justify-content:space-between;height:50px;padding:0 12px;border-bottom:1px solid var(--line)}
header h1{margin:0;font-size:clamp(17px,4.4vw,26px);font-weight:800;letter-spacing:.06em;text-transform:uppercase;white-space:nowrap}
header h1 span{color:var(--red)}
.ib{display:flex;gap:4px}
.ib button{width:36px;height:36px;display:grid;place-items:center;background:none;border:0;border-radius:6px;color:var(--ink);cursor:pointer}
.ib button:hover{background:var(--line)}
svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.sub{margin:10px 0 12px;font-size:13.5px;color:var(--mut)}
.sub a{text-decoration:none;cursor:pointer}.sub a.on{color:var(--ink);font-weight:700;text-decoration:underline;text-underline-offset:3px}
.sub i{font-style:normal;margin:0 6px}
.stage{width:min(100% - 20px,960px,(100vh - 190px)*1.6);aspect-ratio:16/10;border-radius:6px;overflow:hidden;background:#0d1b2a;box-shadow:0 0 0 1px var(--line)}
.stage iframe{width:100%;height:100%;border:0;display:block}
.bar{display:flex;align-items:center;gap:10px;margin:12px 0 0;font-size:14px;color:var(--mut)}
.btn{font-weight:600;font-size:13px;font-family:inherit;padding:6px 12px;border-radius:4px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.btn.red{border-color:#f2b8b5;color:var(--red)}
.btn:hover{background:var(--line)}
.ad{display:flex;align-items:center;gap:12px;width:min(100% - 20px,340px);margin:18px 0 0;padding:8px 10px;border:1px solid var(--line);border-radius:8px;text-decoration:none;background:var(--card)}
.ad img{width:44px;height:44px;border-radius:8px;flex:none}
.ad small{display:block;font-size:10px;color:var(--mut)}
.ad b{display:block;font-size:13px;line-height:1.25}
.ad p{margin:2px 0 0;font-size:11px;color:var(--mut);line-height:1.3}
.ad span.go{flex:none;background:var(--green);color:#fff;font-weight:700;font-size:11px;font-family:inherit;padding:8px 10px;border-radius:4px}
footer{margin:14px 0 24px;text-align:center;font-size:11.5px;color:var(--mut);padding:0 12px}
footer a{color:var(--mut)}footer i{font-style:normal;margin:0 5px}
footer p{margin:0 0 4px}
/* modal */
.ov{position:fixed;inset:0;background:var(--shade);display:none;align-items:flex-start;justify-content:center;padding:36px 12px;z-index:50}
.ov.open{display:flex}
.md{position:relative;width:min(100%,430px);max-height:calc(100vh - 72px);overflow:auto;background:var(--card);border-radius:8px;box-shadow:0 4px 23px rgba(0,0,0,.2);padding:18px 20px 16px}
.md h2{margin:0 0 12px;text-align:center;font-size:17px}
.md h3{margin:4px 0 6px;font-size:15px}
.md p{margin:0 0 10px;font-size:14px}
.md .x{position:absolute;right:10px;top:12px;background:none;border:0;color:var(--ink);cursor:pointer}
.md .x svg{width:20px;height:20px}
.md img.hero{display:block;width:120px;height:120px;border-radius:10px;margin:0 auto 12px}
kbd{display:inline-block;min-width:22px;padding:0 5px;border-radius:4px;background:var(--key);font-weight:700;font-size:12px;line-height:20px;font-family:inherit;text-align:center}
.step{display:none}.step.on{display:block}
.steps-nav{display:flex;justify-content:center;gap:8px;align-items:center;margin-top:12px;font-size:13.5px}
.steps-nav button{background:none;border:0;color:var(--mut);cursor:pointer;font:inherit}
.steps-nav button.nx{color:var(--ink);font-weight:700;text-decoration:underline;text-underline-offset:3px}
.dots{display:flex;gap:5px;justify-content:center;margin-top:10px}.dots i{width:6px;height:6px;border-radius:50%;background:var(--line)}.dots i.on{background:var(--green)}
ol.lv{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px}
ol.lv li{border-radius:4px;padding:7px 6px;text-align:center;color:#fff;font-size:12px;line-height:1.25}
ol.lv li b{display:block;font-size:14px;text-transform:uppercase;letter-spacing:.04em}
ol.lv li:nth-child(odd){background:var(--green)}ol.lv li:nth-child(even){background:var(--yellow)}ol.lv li:last-child{background:var(--red)}
.note{font-size:12.5px;color:var(--mut);text-align:center;margin-top:10px}
.row{display:flex;justify-content:space-between;align-items:center;padding:10px 0;border-bottom:1px solid var(--line);font-size:14px}
.row:last-child{border:0}
.toast{position:fixed;top:64px;left:50%;transform:translateX(-50%);background:var(--ink);color:var(--bg);padding:10px 16px;border-radius:4px;font-weight:700;font-size:14px;opacity:0;pointer-events:none;transition:opacity .2s;z-index:60}
.toast.show{opacity:1}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
@media (max-width:520px){header{padding:0 6px}.ib button{width:32px}.ib{gap:0}}
"""

def build(code):
    t = T[code]
    other = "en" if code == "es" else "es"
    url = f"{SITE}/{t['path']}"
    game_src = f"{GAME}?lang={code}"
    steps = "".join(
        f'<div class="step{" on" if i == 0 else ""}">' + (f'<img class="hero" src="{THUMB}" alt="Jolly Snow Tumble" width="120" height="120">' if i == 0 else "") +
        f'<h3>{h}</h3>{b}</div>' for i, (h, b) in enumerate(t["help"]))
    dots = "".join(f'<i{" class=on" if i == 0 else ""}></i>' for i in range(len(t["help"])))
    levels = "".join(f"<li><b>{n}</b>{i+1}. {html.escape(d)}</li>" for i, (n, d) in enumerate(t["levels"]))
    langs = ' <i>·</i> '.join([f'<a href="/" hreflang="es">Español</a>', f'<a href="/en/" hreflang="en">English</a>'])
    ld = {"@context": "https://schema.org", "@type": "VideoGame", "name": "Jolly Snow Tumble", "url": url,
          "description": t["desc"], "image": THUMB, "inLanguage": code, "genre": ["Platformer", "Arcade", "Christmas"],
          "gamePlatform": ["Web browser", "Android", "iOS", "PC"], "applicationCategory": "Game",
          "operatingSystem": "Any", "isAccessibleForFree": True, "numberOfPlayers": {"@type": "QuantitativeValue", "value": 1},
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
          "sameAs": [t["page"]],
          "publisher": {"@type": "Organization", "name": "JaJaGaming", "url": t["main"], "logo": f"{MAIN}/assets/brand/logo.svg"}}
    J = json.dumps({"copied": t["copied"], "next": t["next"], "done": t["done"], "share": t["share_text"], "title": t["title"]}, ensure_ascii=False)
    doc = f'''<!DOCTYPE html>
<html lang="{code}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{html.escape(t["desc"])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es" href="{SITE}/"><link rel="alternate" hreflang="en" href="{SITE}/en/"><link rel="alternate" hreflang="x-default" href="{SITE}/">
<link rel="icon" href="{THUMB}" type="image/webp">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website"><meta property="og:site_name" content="Jolly Snow Tumble">
<meta property="og:title" content="{t["title"]}"><meta property="og:description" content="{html.escape(t["desc"])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{THUMB}"><meta property="og:locale" content="{"es_MX" if code=="es" else "en_US"}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head><body>
<header>
 <div class="ib"><button type="button" aria-label="{t["a_help"]}" onclick="openM('help')">{ICON["help"]}</button><button type="button" aria-label="{t["a_lv"]}" onclick="openM('lv')">{ICON["lv"]}</button></div>
 <h1>Jolly <span>Snow</span> Tumble</h1>
 <div class="ib"><button type="button" aria-label="{t["a_share"]}" onclick="share()">{ICON["share"]}</button><button type="button" aria-label="{t["a_set"]}" onclick="openM('set')">{ICON["set"]}</button></div>
</header>
<nav class="sub"><a class="on" onclick="focusGame()">{t["nav"][0]}</a><i>·</i><a onclick="openM('lv')">{t["nav"][1]}</a><i>·</i><a onclick="openM('help')">{t["nav"][2]}</a></nav>
<main class="stage" id="stage"><iframe id="game" src="{game_src}" title="Jolly Snow Tumble" allow="autoplay; fullscreen; gamepad" allowfullscreen></iframe></main>
<div class="bar"><button class="btn" type="button" onclick="full()">⛶ {t["full"]}</button><button class="btn red" type="button" onclick="restart()">↻ {t["restart"]}</button></div>
<a class="ad" href="{t["main"]}"><img src="{MAIN}/assets/brand/icon.svg" alt="JaJaGaming"><span style="flex:1;min-width:0"><small>{t["ad_k"]}</small><b>{t["ad_t"]}</b><p>{t["ad_p"]}</p></span><span class="go">{t["ad_b"]}</span></a>
<footer><p>{langs}</p><p>{t["foot"]} <a href="{t["page"]}">JaJaGaming</a> · © {datetime.date.today().year}</p></footer>

<div class="ov" id="help" onclick="if(event.target===this)closeM()"><div class="md" role="dialog" aria-label="{t["help_t"]}">
 <button class="x" type="button" aria-label="{t["a_close"]}" onclick="closeM()">{ICON["x"]}</button><h2>{t["help_t"]}</h2>
 {steps}<div class="dots">{dots}</div>
 <div class="steps-nav"><button type="button" onclick="closeM()">{t["skip"]}</button><span>·</span><button class="nx" id="nx" type="button" onclick="step(1)">{t["next"]}</button></div>
</div></div>
<div class="ov" id="lv" onclick="if(event.target===this)closeM()"><div class="md" role="dialog" aria-label="{t["lv_t"]}">
 <button class="x" type="button" aria-label="{t["a_close"]}" onclick="closeM()">{ICON["x"]}</button><h2>{t["lv_t"]}</h2>
 <ol class="lv">{levels}</ol><p class="note">{t["lv_note"]}</p>
</div></div>
<div class="ov" id="set" onclick="if(event.target===this)closeM()"><div class="md" role="dialog" aria-label="{t["set_t"]}">
 <button class="x" type="button" aria-label="{t["a_close"]}" onclick="closeM()">{ICON["x"]}</button><h2>{t["set_t"]}</h2>
 <div class="row"><span>{t["lang_l"]}</span><span>{langs}</span></div>
 <div class="row"><span>{t["full"]}</span><button class="btn" type="button" onclick="closeM();full()">⛶</button></div>
 <div class="row"><span>{t["restart"]}</span><button class="btn red" type="button" onclick="closeM();restart()">↻</button></div>
</div></div>
<div class="toast" id="toast" role="status"></div>
<script>
{{
const L={J};let cur=0;
const $=id=>document.getElementById(id);
window.openM=id=>{{closeM();$(id).classList.add('open');if(id==='help')show(0);}};
window.closeM=()=>{{document.querySelectorAll('.ov.open').forEach(o=>o.classList.remove('open'));}};
function show(n){{const s=document.querySelectorAll('#help .step'),d=document.querySelectorAll('#help .dots i');cur=n;s.forEach((e,i)=>e.classList.toggle('on',i===n));d.forEach((e,i)=>e.classList.toggle('on',i===n));$('nx').textContent=n===s.length-1?L.done:L.next;}}
window.step=k=>{{const total=document.querySelectorAll('#help .step').length;if(cur+k>=total){{closeM();focusGame();return;}}show(cur+k);}};
window.focusGame=()=>{{try{{$('game').focus();}}catch(e){{}}$('stage').scrollIntoView({{behavior:'smooth',block:'center'}});}};
window.full=()=>{{const s=$('stage');const f=s.requestFullscreen||s.webkitRequestFullscreen;if(f)f.call(s).catch?.(()=>{{}});}};
window.restart=()=>{{const g=$('game');g.src=g.src;}};
function toast(m){{const t=$('toast');t.textContent=m;t.classList.add('show');setTimeout(()=>t.classList.remove('show'),1800);}}
window.share=async()=>{{const data={{title:L.title,text:L.share,url:location.href.split('#')[0]}};try{{if(navigator.share){{await navigator.share(data);return;}}}}catch(e){{return;}}try{{await navigator.clipboard.writeText(L.share+' '+data.url);toast(L.copied);}}catch(e){{toast(data.url);}}}};
document.addEventListener('keydown',e=>{{if(e.key==='Escape')closeM();}});
try{{if(!localStorage.getItem('jst_seen')){{openM('help');localStorage.setItem('jst_seen','1');}}}}catch(e){{}}
}}
</script>
</body></html>'''
    out = os.path.join(ROOT, t["path"], "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)

for c in T:
    build(c)
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
open(os.path.join(ROOT, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' +
    "".join(f'<url><loc>{SITE}/{p}</loc><lastmod>{TODAY}</lastmod><xhtml:link rel="alternate" hreflang="es" href="{SITE}/"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}/en/"/></url>' for p in ["", "en/"]) +
    "</urlset>\n")
print("OK")
