PAGE = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1182 — Grief Journal</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 500px at 12% -10%,#2b0a15,transparent),radial-gradient(800px 520px at 112% 112%,#2b0a15,transparent),#1c060d;color:#fff1f3}
.wrap{max-width:1180px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#fff1f3;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#fb7185,#9f1239);color:#140a10}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#e3b3bc;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1fr minmax(280px,400px);gap:18px;margin-top:22px}
@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);box-shadow:0 24px 60px rgba(0,0,0,.35);min-width:0}
.curtain{display:flex;gap:6px;height:230px;border-radius:18px;overflow:hidden}.curtain span{flex:1;background:linear-gradient(90deg,#9f1239,#fb7185,#9f1239);opacity:.85;border-radius:0 0 40px 40px}.curtain span:nth-child(even){opacity:.45;transform:translateY(-14px)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px}
.kpi b{font-size:30px;display:block;overflow-wrap:anywhere}.kpi span{color:#e3b3bc;font-size:13px;text-transform:uppercase;letter-spacing:.08em}
.row{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;padding:13px 16px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:10px;border-left:6px solid #fb7185}
.row small{color:#e3b3bc}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:rgba(0,0,0,.35);color:#fff1f3;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#fb7185,#9f1239);color:#140a10;cursor:pointer;margin-top:12px}
.note{color:#e3b3bc;font-size:14px;line-height:1.55;margin-top:18px}
.notecard{border:1px solid #fb718566;border-radius:18px;padding:14px 16px;margin-top:16px;background:rgba(255,255,255,.05)}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1182</strong></div>
<nav class="pill" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="hero"></h2><div class="curtain" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div>
<div class="notecard"><strong data-i18n="note_label"></strong><p id="note" class="note" style="margin:6px 0 0"></p></div></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="k1"></span><b id="k1">–</b></div>
<div class="kpi"><span data-i18n="k2"></span><b id="k2">–</b></div>
<div class="kpi"><span data-i18n="k3"></span><b id="k3">–</b></div>
<div class="kpi"><span data-i18n="k4"></span><b id="k4">–</b></div></div>
<h2 data-i18n="list"></h2><div id="items"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try_"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button>
<p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p>
</div>
<script>
const I18N={en:{title:"Grief Journal",subtitle:"Journal entries with mood, tags and gentle writing prompts — streaks and patterns over time, privately on your machine.",indicators:"Indicators",try_:"Try with your data",tryhint:"Paste JSON like the example file and analyze locally. Nothing leaves this machine.",analyze:"Analyze",limits:"Honest limits: a private, local organizer. It does not replace professional, medical or psychological support, and it offers no crisis counselling. If things feel unbearable, please reach out to a trusted person or a local support line in your country.",ok:"Updated.",err:"Invalid JSON or data.",hero:"Behind the curtain",k1:"Entries",k2:"Words written",k3:"Mean mood (1–5)",k4:"Day streak",list:"Recent entries",note_label:"Writing prompt",note_p0:"Write about an ordinary moment you shared.",note_p1:"What would you like to tell them about today?",note_p2:"Describe a place that holds a memory.",note_p3:"Write about something small that helped this week."},pt:{title:"Diário de Luto",subtitle:"Entradas de diário com humor, etiquetas e convites gentis de escrita — sequências e padrões ao longo do tempo, em privado na sua máquina.",indicators:"Indicadores",try_:"Experimente com seus dados",tryhint:"Cole JSON como o arquivo de exemplo e analise localmente. Nada sai desta máquina.",analyze:"Analisar",limits:"Limites honestos: um organizador local e privado. Não substitui apoio profissional, médico ou psicológico, e não oferece aconselhamento de crise. Se estiver insuportável, procure uma pessoa de confiança ou uma linha de apoio local do seu país.",ok:"Atualizado.",err:"JSON ou dados inválidos.",hero:"Atrás da cortina",k1:"Entradas",k2:"Palavras escritas",k3:"Humor médio (1–5)",k4:"Sequência de dias",list:"Entradas recentes",note_label:"Convite de escrita",note_p0:"Escreva sobre um momento comum que vocês compartilharam.",note_p1:"O que você gostaria de contar sobre hoje?",note_p2:"Descreva um lugar que guarda uma memória.",note_p3:"Escreva sobre algo pequeno que ajudou nesta semana."},es:{title:"Diario de Duelo",subtitle:"Entradas de diario con ánimo, etiquetas e invitaciones amables a escribir: rachas y patrones en el tiempo, en privado en tu máquina.",indicators:"Indicadores",try_:"Prueba con tus datos",tryhint:"Pega JSON como el archivo de ejemplo y analiza localmente. Nada sale de esta máquina.",analyze:"Analizar",limits:"Límites honestos: un organizador local y privado. No sustituye el apoyo profesional, médico o psicológico, y no ofrece asesoramiento en crisis. Si se vuelve insoportable, busca a una persona de confianza o una línea de apoyo local de tu país.",ok:"Actualizado.",err:"JSON o datos no válidos.",hero:"Tras la cortina",k1:"Entradas",k2:"Palabras escritas",k3:"Ánimo medio (1–5)",k4:"Racha de días",list:"Entradas recientes",note_label:"Invitación a escribir",note_p0:"Escribe sobre un momento común que compartieron.",note_p1:"¿Qué te gustaría contarle sobre hoy?",note_p2:"Describe un lugar que guarda un recuerdo.",note_p3:"Escribe sobre algo pequeño que ayudó esta semana."}};
let lang=localStorage.getItem("ara1182-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data;
 ["k1","k2","k3","k4"].forEach((k,i)=>document.getElementById(k).textContent=d.kpis[i]);
 document.getElementById("note").textContent=I18N[lang][d.note_key]||"";
 document.getElementById("items").innerHTML=d.items.map(it=>'<div class="row"><span><strong>'+esc(it.label)+'</strong><br><small>'+esc(it.detail)+'</small></span><strong>'+esc(it.value)+'</strong></div>').join("");}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1182-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/journal",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({"entries": [{"date": "2026-12-12", "title": "First quiet morning", "mood": 2, "tags": ["home", "morning"], "words": 180}, {"date": "2026-12-13", "title": "A song on the radio", "mood": 2, "tags": ["music"], "words": 320}, {"date": "2026-12-14", "title": "Soup like hers", "mood": 3, "tags": ["food", "home"], "words": 260}, {"date": "2026-12-15", "title": "Hard afternoon", "mood": 1, "tags": ["work"], "words": 140}, {"date": "2026-12-16", "title": "Walk by the river", "mood": 3, "tags": ["walk", "nature"], "words": 410}, {"date": "2026-12-17", "title": "The kitchen light", "mood": 3, "tags": ["home", "morning"], "words": 240}]},null,2);
apply();
</script></body></html>
'''
